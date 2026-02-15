from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from configs.settings import settings
from src.health.schemas import HealthResponse
from src.health.services import check_all_services

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    docs_url="/",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGIN,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check() -> HealthResponse:
    return await check_all_services()
