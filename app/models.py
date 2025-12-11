from typing import Optional, List
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

class Role(SQLModel, table=True):
    __tablename__ = "roles"

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    description: Optional[str] = None
    users: List["User"] = Relationship(back_populates="role")


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, nullable=False, unique=True)
    password: str
    name: Optional[str] = None
    role_id: Optional[int] = Field(default=None, foreign_key="roles.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    role: Optional[Role] = Relationship(back_populates="users")
    enrollments: List["Enrollment"] = Relationship(back_populates="user")
    payments: List["Payment"] = Relationship(back_populates="user")
    authored_courses: List["Course"] = Relationship(back_populates="author")


class Course(SQLModel, table=True):
    __tablename__ = "courses"

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    description: Optional[str] = None
    author_id: Optional[int] = Field(default=None, foreign_key="users.id")
    price: float = Field(default=0.0)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    author: Optional[User] = Relationship(back_populates="authored_courses")
    lessons: List["Lesson"] = Relationship(back_populates="course")
    enrollments: List["Enrollment"] = Relationship(back_populates="course")
    payments: List["Payment"] = Relationship(back_populates="course")


class Lesson(SQLModel, table=True):
    __tablename__ = "lessons"

    id: Optional[int] = Field(default=None, primary_key=True)
    course_id: int = Field(foreign_key="courses.id")
    title: str = Field(index=True)
    content: Optional[str] = None
    media_url: Optional[str] = None
    position: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    course: Optional[Course] = Relationship(back_populates="lessons")


class Enrollment(SQLModel, table=True):
    __tablename__ = "enrollments"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    course_id: int = Field(foreign_key="courses.id")
    enrolled_at: datetime = Field(default_factory=datetime.utcnow)
    progress: float = Field(default=0.0, ge=0.0, le=100.0)

    user: Optional[User] = Relationship(back_populates="enrollments")
    course: Optional[Course] = Relationship(back_populates="enrollments")


class Payment(SQLModel, table=True):
    __tablename__ = "payments"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    course_id: int = Field(foreign_key="courses.id")
    amount: float = Field(default=0.0, ge=0.0)
    status: str = Field(default="pending")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    user: Optional[User] = Relationship(back_populates="payments")
    course: Optional[Course] = Relationship(back_populates="payments")
