from app.domain.enums import CitizenRole, BuildingType
from pydantic import BaseModel, ConfigDict

class CitizenRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    role: CitizenRole

    assigned_building_id: int | None

class BuildingRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    type: BuildingType
    production_per_tick: int
    max_workers: int

    workers_count: int = 0

class CityShort(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    energy: int


class CityRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    energy: int

    buildings: list[BuildingRead]
    population: list[CitizenRead]

    population_count: int = 0
    total_workers: int = 0