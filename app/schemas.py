from typing import Optional
from pydantic import BaseModel, EmailStr, validator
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

    @validator('password')
    def password_length(cls, v):
        if len(v) < 6:
            raise ValueError('Password must be at least 6 characters long')
        return v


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

    @validator('price')
    def price_non_negative(cls, v):
        if v is not None and v < 0:
            raise ValueError('Price cannot be negative')
        return v


class CourseRead(BaseModel):
    id: int
    title: str
    description: Optional[str]
    price: float
    author_id: Optional[int]
    created_at: datetime

    class Config:
        orm_mode = True


class LessonCreate(BaseModel):
    title: str
    content: Optional[str] = None
    media_url: Optional[str] = None
    position: Optional[int] = 0


class LessonRead(BaseModel):
    id: int
    course_id: int
    title: str
    content: Optional[str]
    media_url: Optional[str]
    position: int
    created_at: datetime

    class Config:
        orm_mode = True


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

    @validator('amount')
    def amount_positive(cls, v):
        if v <= 0:
            raise ValueError('Amount must be positive')
        return v


class PaymentRead(BaseModel):
    id: int
    user_id: int
    course_id: int
    amount: float
    status: str
    created_at: datetime

    class Config:
        orm_mode = True