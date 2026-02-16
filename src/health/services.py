import httpx
import psycopg
from src.health.enums import ServiceStatus
from src.health.schemas import HealthResponse, ServiceHealth
from configs.settings import settings
from configs.logger import logger

async def check_postgres() -> ServiceHealth:
    try:
        with psycopg.connect(settings.DATABASE_URL, connect_timeout=5) as conn:
            conn.execute("SELECT 1")
        status = ServiceStatus.HEALTHY
        message = "Postgres is healthy"
    except Exception as exc:
        logger.warning(f"PostgreSQL health check failed: {exc}")
        status = ServiceStatus.UNHEALTHY
        message = str(exc)

    return ServiceHealth(status=status, name="Postgres", message=message)


async def check_keycloak() -> ServiceHealth:
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(f"{settings.KEYCLOAK_URL}/realms/master")
            status = ServiceStatus.HEALTHY if response.status_code == 200 else ServiceStatus.UNHEALTHY
            message = "Keycloak is healthy"
    except Exception as exc:
        logger.warning(f"Keycloak health check failed: {exc}")
        status = ServiceStatus.UNHEALTHY
        message = str(exc)


    return ServiceHealth(status=status, name="Keycloak", message=message)


async def check_all_services() -> HealthResponse:
    services = [await check_postgres(), await check_keycloak()]
    all_status = [service.status for service in services]

    status = ServiceStatus.UNHEALTHY if ServiceStatus.UNHEALTHY in all_status else ServiceStatus.HEALTHY
    return HealthResponse(status=status, services=services)
