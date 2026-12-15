from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

import os

class Base(DeclarativeBase):
    pass

ASYNC_DB_URL = os.getenv("DATABASE_URL_ASYNC")

engine = create_async_engine(ASYNC_DB_URL, echo=True, future=True)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

SYNC_DB_URL = os.getenv("DATABASE_URL_SYNC") 
sync_engine = create_engine(SYNC_DB_URL, echo=True)
SyncSessionLocal = sessionmaker(bind=sync_engine)


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session