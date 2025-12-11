import asyncio
from app.db import engine, create_db_and_tables
from app.models import User, Role, Permission, Course
from app.auth import get_password_hash
from sqlmodel import Session


async def init_database():
    await create_db_and_tables()

    async with Session(engine) as session:
        # Create roles
        admin_role = Role(name="admin", description="Administrator")
        instructor_role = Role(name="instructor", description="Course Instructor")
        student_role = Role(name="student", description="Student")

        session.add_all([admin_role, instructor_role, student_role])
        await session.commit()

        # Create admin user
        admin_user = User(
            email="admin@example.com",
            password=get_password_hash("admin123"),
            name="Admin User",
            role_id=admin_role.id
        )

        session.add(admin_user)
        await session.commit()

        print("Database initialized successfully!")


if __name__ == "__main__":
    asyncio.run(init_database())