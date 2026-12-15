from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.domain.models import City, Building, Citizen


async def list_cities(session: AsyncSession) -> list[City]:
    """Каталог"""
    result = await session.scalars(select(City).order_by(City.id))

    return list(result.all())


async def get_city_full(session: AsyncSession, city_id: int) -> City | None:
    """Деталь"""
    stmt = (
        select(City)
        .where(City.id == city_id)
        .options(
            selectinload(City.buildings),

            selectinload(City.population),
        )
    )
    return await session.scalar(stmt)