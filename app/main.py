from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app import crud, auth
from app.schemas import UserCreate, UserRead, Token, CourseCreate, CourseRead, LessonCreate, EnrollmentRead, \
    PaymentCreate, PaymentRead
from app.deps import get_current_user
from app.db import create_db_and_tables
from app.models import User
import httpx
import os

app = FastAPI(title="Online Learning Platform API", version="1.0")


@app.on_event("startup")
async def on_startup():
    await create_db_and_tables()
    print("✅ Database tables created successfully")

    # Create default roles if they don't exist
    roles = ["admin", "instructor", "student"]
    for role_name in roles:
        existing_role = await crud.get_role_by_name(role_name)
        if not existing_role:
            await crud.create_role(role_name, f"{role_name.capitalize()} role")
            print(f"✅ Created default role: {role_name}")


@app.get("/")
async def root():
    return {"message": "Online Learning Platform API", "version": "1.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "backend"}

@app.post("/auth/register", response_model=UserRead)
async def register(user_in: UserCreate):
    existing = await crud.get_user_by_email(user_in.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = auth.get_password_hash(user_in.password)

    # Assign student role by default
    student_role = await crud.get_role_by_name("student")
    role_id = student_role.id if student_role else None

    user = await crud.create_user(user_in.email, hashed, user_in.name, role_id)
    return user


@app.post("/auth/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = await crud.get_user_by_email(form_data.username)
    if not user or not auth.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    access_token = auth.create_access_token(user.id)
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/users/me", response_model=UserRead)
async def read_users_me(current: User = Depends(get_current_user)):
    return current


@app.post("/courses/", response_model=CourseRead)
async def create_course(course: CourseCreate, current: User = Depends(get_current_user)):
    new_course = await crud.create_course(course.title, course.description, current.id, price=course.price)
    return new_course


@app.get("/courses/", response_model=list[CourseRead])
async def list_courses():
    return await crud.list_courses()


@app.get("/courses/{course_id}", response_model=CourseRead)
async def get_course(course_id: int):
    course = await crud.get_course(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@app.post("/payments/test", response_model=PaymentRead)
async def test_payment(payload: PaymentCreate, current: User = Depends(get_current_user)):
    payment = await crud.create_payment(current.id, payload.course_id, payload.amount)
    return payment

@app.get("/test")
async def test_endpoint():
    return {"message": "API is working correctly"}