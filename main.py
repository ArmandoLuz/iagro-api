from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from configs.settings import settings
from src.health.schemas import HealthResponse
from src.health.services import check_all_services
from src.auth.routers import router as auth_router
from src.users.router import router as users_router
from src.property.routes import router as property_router
from src.herd.routes import router as herd_router
from src.animal.routes import router as animal_router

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


app.include_router(auth_router)
app.include_router(users_router)
app.include_router(property_router)
app.include_router(herd_router)
app.include_router(animal_router)

@app.get("/health")
async def health_check() -> HealthResponse:
    return await check_all_services()
