from fastapi import FastAPI, Depends, HTTPException, status
from app import crud, auth
from app.schemas import UserCreate, UserRead, Token, CourseCreate, CourseRead, LessonCreate, EnrollmentRead, PaymentCreate, PaymentRead
from app.deps import get_current_user
from app.db import create_db_and_tables
from fastapi.security import OAuth2PasswordRequestForm
import asyncio
import os
import httpx

app = FastAPI(title="Online Learning Platform API", version="1.0")

@app.on_event("startup")
async def on_startup():
    await create_db_and_tables()

# Auth
@app.post("/auth/register", response_model=UserRead)
async def register(user_in: UserCreate):
    existing = await crud.get_user_by_email(user_in.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = auth.get_password_hash(user_in.password)
    user = await crud.create_user(user_in.email, hashed, user_in.name)
    return user

@app.post("/auth/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = await crud.get_user_by_email(form_data.username)
    if not user or not auth.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    access_token = auth.create_access_token(user.id)
    return {"access_token": access_token, "token_type": "bearer"}

# Users
@app.get("/users/me", response_model=UserRead)
async def read_users_me(current=Depends(get_current_user)):
    return current

# Courses
@app.post("/courses/", response_model=CourseRead)
async def create_course(course: CourseCreate, current = Depends(get_current_user)):
    new = await crud.create_course(course.title, course.description, current.id, price=course.price)
    return new

@app.get("/courses/", response_model=list[CourseRead])
async def list_courses():
    return await crud.list_courses()

@app.get("/courses/{course_id}", response_model=CourseRead)
async def get_course(course_id: int):
    c = await crud.get_course(course_id)
    if not c:
        raise HTTPException(status_code=404, detail="Course not found")
    return c

# Lessons
@app.post("/courses/{course_id}/lessons")
async def create_lesson(course_id: int, payload: LessonCreate, current = Depends(get_current_user)):
    c = await crud.get_course(course_id)
    if not c:
        raise HTTPException(404, "Course not found")
    lesson = await crud.create_lesson(course_id, payload.title, payload.content or "", payload.media_url or "", payload.position or 0)
    return lesson

# Enrollment
@app.post("/courses/{course_id}/enroll", response_model=EnrollmentRead)
async def enroll(course_id: int, current = Depends(get_current_user)):
    course = await crud.get_course(course_id)
    if not course:
        raise HTTPException(404, "Course not found")
    enrollment = await crud.enroll_user(current.id, course_id)
    return enrollment

# Payment (uses mock service)
@app.post("/payments/create", response_model=PaymentRead)
async def create_payment(payload: PaymentCreate, current = Depends(get_current_user)):
    payment = await crud.create_payment(current.id, payload.course_id, payload.amount, status="pending")
    mock_url = os.getenv("PAYMENT_MOCK_URL", "http://mock-payment:8000")
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.post(f"{mock_url}/pay", json={"payment_id": payment.id, "amount": payload.amount})
            resp.raise_for_status()
            result = resp.json()
            return payment
        except Exception:
            return payment
