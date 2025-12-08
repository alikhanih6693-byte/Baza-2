from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

class Role(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str] = None
    users: list["User"] = Relationship(back_populates="role")
    permissions: list["RolePermission"] = Relationship(back_populates="role")

class Permission(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str] = None
    roles: list["RolePermission"] = Relationship(back_populates="permission")

class RolePermission(SQLModel, table=True):
    role_id: Optional[int] = Field(default=None, foreign_key="role.id", primary_key=True)
    permission_id: Optional[int] = Field(default=None, foreign_key="permission.id", primary_key=True)
    role: Optional[Role] = Relationship(back_populates="permissions")
    permission: Optional[Permission] = Relationship(back_populates="roles")

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, nullable=False, unique=True)
    password: str
    name: Optional[str] = None
    role_id: Optional[int] = Field(default=None, foreign_key="role.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    role: Optional[Role] = Relationship(back_populates="users")
    enrollments: list["Enrollment"] = Relationship(back_populates="user")
    payments: list["Payment"] = Relationship(back_populates="user")

class Course(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    author_id: Optional[int] = Field(default=None, foreign_key="user.id")
    price: Optional[float] = 0.0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    author: Optional[User] = Relationship()
    lessons: list["Lesson"] = Relationship(back_populates="course")
    enrollments: list["Enrollment"] = Relationship(back_populates="course")
    payments: list["Payment"] = Relationship(back_populates="course")

class Lesson(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    course_id: Optional[int] = Field(default=None, foreign_key="course.id")
    title: str
    content: Optional[str] = None
    media_url: Optional[str] = None
    position: Optional[int] = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    course: Optional[Course] = Relationship(back_populates="lessons")

class Enrollment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")
    course_id: Optional[int] = Field(default=None, foreign_key="course.id")
    enrolled_at: datetime = Field(default_factory=datetime.utcnow)
    progress: Optional[float] = 0.0
    user: Optional[User] = Relationship(back_populates="enrollments")
    course: Optional[Course] = Relationship(back_populates="enrollments")

class Payment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")
    course_id: Optional[int] = Field(default=None, foreign_key="course.id")
    amount: float = 0.0
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    user: Optional[User] = Relationship(back_populates="payments")
    course: Optional[Course] = Relationship(back_populates="payments")
