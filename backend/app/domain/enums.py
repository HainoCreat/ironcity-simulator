from enum import Enum

class CitizenRole(str, Enum):
    WORKER = "рабочий"
    POLICE = "полиция"

class BuildingType(str, Enum):
    FARM = "производство"
    POWER = "энергия"