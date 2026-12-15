from datetime import datetime, timezone
from typing import Text
from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from app.infrastructure.database import Base, enum_column
from app.domain.enums import CitizenRole, BuildingType

def utcnow() -> datetime:
    return datetime.now(timezone.utc)

class City(Base):
    __tablename__ = "cities"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100), default="Colony Alpha")

    energy: Mapped[int] = mapped_column(default=200)

    last_tick_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    population: Mapped[list["Citizen"]] = relationship(
        back_populates="city", cascade="all, delete-orphan"
    )
    buildings: Mapped[list["Building"]] = relationship(
        back_populates="city", cascade="all, delete-orphan"
    )

class Citizen(Base):
    __tablename__ = "citizens"

    id: Mapped[int] = mapped_column(primary_key=True)
    city_id: Mapped[int] = mapped_column(ForeignKey("cities.id", ondelete="CASCADE"))

    role: Mapped[CitizenRole] = mapped_column(
        enum_column(CitizenRole),
        default=CitizenRole.WORKER,
        nullable=False,
    )

    assigned_building_id: Mapped[int | None] = mapped_column(
        ForeignKey("buildings.id"), nullable=True
    )

    city: Mapped["City"] = relationship(back_populates="population")
    assigned_building: Mapped["Building | None"] = relationship(
        back_populates="workers"
    )

class Building(Base):
    __tablename__ = "buildings"

    id: Mapped[int] = mapped_column(primary_key=True)
    city_id: Mapped[int] = mapped_column(ForeignKey("cities.id"))

    type: Mapped[BuildingType] = mapped_column(
        enum_column(BuildingType), nullable=False
    )

    production_per_tick: Mapped[int] = mapped_column(default=10)

    max_workers: Mapped[int] = mapped_column(default=5)

    city: Mapped["City"] = relationship(back_populates="buildings")
    workers: Mapped[list["Citizen"]] = relationship(
        back_populates="assigned_building"
    )

class EventLog(Base):
    __tablename__ = "event_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    city_id: Mapped[int] = mapped_column(ForeignKey("cities.id"))

    tick_number: Mapped[int]
    event_type: Mapped[str] = mapped_column(String(50)) 
    # message: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)