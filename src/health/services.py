import httpx
import psycopg
from loguru import logger

from src.config.settings import settings
from src.health.enums import ServiceStatus
from src.health.schemas import HealthResponse, ServiceHealth


async def check_postgres() -> ServiceHealth:
    try:
        with psycopg.connect(settings.DATABASE_URL, connect_timeout=5) as conn:
            conn.execute("SELECT 1")
        status = ServiceStatus.HEALTHY
    except Exception as exc:
        logger.warning(f"PostgreSQL health check failed: {exc}")
        status = ServiceStatus.UNHEALTHY

    return ServiceHealth(status=status, name="Postgres")


async def check_minio() -> ServiceHealth:
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"http://{settings.MINIO_ENDPOINT}/minio/health/live")
            status = ServiceStatus.HEALTHY if response.status_code == 200 else ServiceStatus.UNHEALTHY
    except Exception as e:
        logger.warning(f"MinIO health check failed: {e}")
        status = ServiceStatus.UNHEALTHY

    return ServiceHealth(status=status, name="MinIO")


async def check_keycloak() -> ServiceHealth:
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{settings.KEYCLOAK_URL}/realms/master")
            status = ServiceStatus.HEALTHY if response.status_code == 200 else ServiceStatus.UNHEALTHY
    except Exception as e:
        logger.warning(f"Keycloak health check failed: {e}")
        status = ServiceStatus.UNHEALTHY

    return ServiceHealth(status=status, name="Keycloak")


async def check_all_services() -> HealthResponse:
    services = [await check_postgres(), await check_minio(), await check_keycloak()]
    all_status = [service.status for service in services]

    status = ServiceStatus.UNHEALTHY if ServiceStatus.UNHEALTHY in all_status else ServiceStatus.HEALTHY
    return HealthResponse(status=status, services=services)
