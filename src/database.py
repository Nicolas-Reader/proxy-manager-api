from typing import AsyncGenerator, Annotated

from fastapi import Depends
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

from src.config import settings, get_redis

engine = create_async_engine(
    url=settings.DB_URL,
    echo=True,
    # poll_size=5,
    # max_overflow=10
)

session = async_sessionmaker(engine, expire_on_commit=False)

async def get_session() -> AsyncGenerator:
    async with session() as s:
        yield s

SessionDep = Annotated[AsyncSession, Depends(get_session)]
RedisDep = Annotated[Redis, Depends(get_redis)]


class Base(DeclarativeBase):
    pass

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def drop_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
