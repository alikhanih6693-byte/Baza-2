from typing import Optional, List
from pydantic import BaseModel, EmailStr
from datetime import datetime

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[int] = None

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    name: Optional[str] = None

class UserRead(BaseModel):
    id: int
    email: EmailStr
    name: Optional[str]
    role_id: Optional[int]
    created_at: datetime

    class Config:
        orm_mode = True

class CourseCreate(BaseModel):
    title: str
    description: Optional[str] = None
    price: Optional[float] = 0.0

class CourseRead(BaseModel):
    id: int
    title: str
    description: Optional[str]
    price: Optional[float]
    author_id: Optional[int]
    created_at: datetime

    class Config:
        orm_mode = True

class LessonCreate(BaseModel):
    title: str
    content: Optional[str] = None
    media_url: Optional[str] = None
    position: Optional[int] = 0

class EnrollmentRead(BaseModel):
    id: int
    user_id: int
    course_id: int
    progress: float
    enrolled_at: datetime
    class Config:
        orm_mode = True

class PaymentCreate(BaseModel):
    course_id: int
    amount: float

class PaymentRead(BaseModel):
    id: int
    user_id: int
    course_id: int
    amount: float
    status: str
    created_at: datetime
    class Config:
        orm_mode = True
