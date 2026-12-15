from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

from sqlalchemy import Enum as SAEnum

from dotenv import load_dotenv

load_dotenv()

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

def enum_column(enum_cls):
    return SAEnum(
        enum_cls,
        native_enum=False,
        length=50,
        validate_strings=True,
    )