from sqladmin import ModelView
from app.domain.models import City, Citizen, Building

class CityAdmin(ModelView, model=City):
    colum_list = [City.id, City.title, City.energy]
    colum_list_seacrh = [City.id, City.title]