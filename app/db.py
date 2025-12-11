import os
from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql+asyncpg://ulms_user:ulms_password@db:5432/ulms_db"


engine = create_async_engine(DATABASE_URL, echo=True, future=True)
async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

async def create_db_and_tables():
    from app.models import User, Course, Lesson, Enrollment, Payment, Role
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)