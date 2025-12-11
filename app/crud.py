from sqlmodel import select
from app.models import User, Course, Lesson, Enrollment, Payment, Role
from app.db import async_session
from typing import Optional, List

async def get_user_by_email(email: str) -> Optional[User]:
    async with async_session() as session:
        result = await session.execute(select(User).where(User.email == email))
        return result.scalars().first()

async def create_user(email: str, hashed_password: str, name: Optional[str] = None, role_id: Optional[int] = None) -> User:
    async with async_session() as session:
        user = User(email=email, password=hashed_password, name=name, role_id=role_id)
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return user

async def get_user(user_id: int) -> Optional[User]:
    async with async_session() as session:
        return await session.get(User, user_id)

async def create_course(title: str, description: Optional[str], author_id: int, price: float = 0.0) -> Course:
    async with async_session() as session:
        course = Course(title=title, description=description, author_id=author_id, price=price)
        session.add(course)
        await session.commit()
        await session.refresh(course)
        return course

async def list_courses() -> List[Course]:
    async with async_session() as session:
        result = await session.execute(select(Course))
        return result.scalars().all()

async def get_course(course_id: int) -> Optional[Course]:
    async with async_session() as session:
        return await session.get(Course, course_id)

async def create_lesson(course_id: int, title: str, content: str, media_url: str, position: int) -> Lesson:
    async with async_session() as session:
        lesson = Lesson(course_id=course_id, title=title, content=content, media_url=media_url, position=position)
        session.add(lesson)
        await session.commit()
        await session.refresh(lesson)
        return lesson

async def get_lessons_by_course(course_id: int) -> List[Lesson]:
    async with async_session() as session:
        result = await session.execute(select(Lesson).where(Lesson.course_id == course_id).order_by(Lesson.position))
        return result.scalars().all()

async def enroll_user(user_id: int, course_id: int) -> Enrollment:
    async with async_session() as session:
        enrollment = Enrollment(user_id=user_id, course_id=course_id)
        session.add(enrollment)
        await session.commit()
        await session.refresh(enrollment)
        return enrollment

async def create_payment(user_id: int, course_id: int, amount: float, status: str = "pending") -> Payment:
    async with async_session() as session:
        payment = Payment(user_id=user_id, course_id=course_id, amount=amount, status=status)
        session.add(payment)
        await session.commit()
        await session.refresh(payment)
        return payment

async def update_payment_status(payment_id: int, status: str) -> None:
    async with async_session() as session:
        payment = await session.get(Payment, payment_id)
        if payment:
            payment.status = status
            await session.commit()

# Role functions
async def create_role(name: str, description: Optional[str] = None) -> Role:
    async with async_session() as session:
        role = Role(name=name, description=description)
        session.add(role)
        await session.commit()
        await session.refresh(role)
        return role

async def get_role_by_name(name: str) -> Optional[Role]:
    async with async_session() as session:
        result = await session.execute(select(Role).where(Role.name == name))
        return result.scalars().first()