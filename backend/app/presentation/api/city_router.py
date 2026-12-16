from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.infrastructure.database import get_db
from app.application.schemas import CityRead, CityShort
from app.application.services import city_service

router = APIRouter(prefix="/cities", tags=["cities"])

@router.get("/", response_model=list[CityShort])
async def list(session: AsyncSession = Depends(get_db)):
    lists = await city_service.list_cities(session)

    return lists

@router.get("/{city_id}", response_model=CityRead)
async def get_city(city_id: int, session: AsyncSession = Depends(get_db)):
    city = await city_service.get_city_full(session, city_id)
    if not city:
        raise HTTPException(status_code=404, detail="City not found")

    payload = CityRead.model_validate(city)

    payload.population_count = len(city.population)

    payload.total_workers = sum(
        1 for c in city.population if c.role == "worker"
    )

    workers_by_building: dict[int, int] = {}
    for c in city.population:
        if c.assigned_building_id is not None:
            workers_by_building[c.assigned_building_id] = (
                workers_by_building.get(c.assigned_building_id, 0) + 1
            )

    for b in payload.buildings:
        b.workers_count = workers_by_building.get(b.id, 0)

    return payload