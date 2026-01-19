from sqlmodel import create_engine, SQLModel, Session
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
import os

DATABASE_URL = os.getenv('DATABASE_URL')

if DATABASE_URL:
    engine = create_async_engine(DATABASE_URL, future=True)
else:
    engine = create_async_engine('sqlite+aiosqlite:///./dev.db', future=True)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

def get_session():
    return AsyncSession(engine)
