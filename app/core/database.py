from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings
import asyncio

engine = create_async_engine(settings.DATABASE_URL, future=True, echo=True)

AsyncSessionLocal = sessionmaker(engine, expire_on_commit=False, future=True, class_=AsyncSession)


class Base(DeclarativeBase):
    pass


# dependency
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
        await session.close()
