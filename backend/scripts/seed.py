import asyncio

import random

from datetime import datetime, timezone

from app.domain.models import Building, Citizen, City, EventLog
from app.domain.enums import CitizenRole, BuildingType

from sqlalchemy import select

from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database import AsyncSessionLocal

#Константы
CITY_TITLE = "Альфа"

CITY_ENERGY = 200

POPULATION_SIZE = 100

BUILDINGS_PRESET: list[tuple[BuildingType, int, int]] = [
    (BuildingType.FARM, 10, 10),  
    (BuildingType.POWER, 5, 5), 
]

async def seed(session: AsyncSession) -> None:

    existing = await session.scalar(select(City).limit(1))

    if existing:
        print(f"City already exists (id={existing.id}), skipping seed.")
        return

    city = City(title=CITY_TITLE, energy=CITY_ENERGY)

    session.add(city)

    await session.flush()
    buildings: list[Building] = []

    for btype, prod, max_w in BUILDINGS_PRESET:

        b = Building(
            city_id=city.id,            
            type=btype,              
            production_per_tick=prod,      
            max_workers=max_w,            
        )

        session.add(b)

        buildings.append(b)

    await session.flush()

    citizens: list[Citizen] = []

    for _ in range(POPULATION_SIZE):

        c = Citizen(
            city_id=city.id,    
            role=CitizenRole.WORKER,   
        )

        session.add(c)

        citizens.append(c)

    await session.flush()

    pool = iter(citizens)

    for b in buildings:

        for _ in range(b.max_workers):

            try:
                c = next(pool)

            except StopIteration:
                break

            c.assigned_building_id = b.id

            c.role = CitizenRole.WORKER

    session.add(EventLog(
        city_id=city.id,
        tick_number=0,        
        event_type="tick",  
    ))

    await session.commit()

    print(
        f"Seeded city id={city.id}, "
        f"citizens={len(citizens)}, buildings={len(buildings)}"
    )


async def main() -> None:
    random.seed(42)
    async with AsyncSessionLocal() as session:
        await seed(session)

if __name__ == "__main__":

    asyncio.run(main())