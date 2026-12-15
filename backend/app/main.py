from app.api.city_router import router as city_router
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"status": "200"}

app.include_router(city_router)