from .models import User
from .schemas import UserCreate
from .database import get_session
from sqlmodel import select
from .auth import verify_password

async def get_user_by_email(session, email: str):
    async with session as s:
        result = await s.exec(select(User).where(User.email == email))
        return result.first()

async def create_user(session, user: UserCreate, hashed_password: str):
    async with session as s:
        db_user = User(email=user.email, full_name=user.full_name, hashed_password=hashed_password)
        s.add(db_user)
        await s.commit()
        await s.refresh(db_user)
        return db_user

async def authenticate_user(session, email: str, password: str):
    async with session as s:
        result = await s.exec(select(User).where(User.email == email))
        user = result.first()
        if not user or not user.hashed_password:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user
