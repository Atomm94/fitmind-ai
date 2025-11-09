from fastapi import FastAPI
from app.routers import recommend

app = FastAPI(title="FitMind AI Service")

app.include_router(recommend.router)
