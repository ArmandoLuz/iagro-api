from pydantic import BaseModel, Field

from src.health.enums import ServiceStatus


class ServiceHealth(BaseModel):
    name: str = Field(...)
    status: ServiceStatus = Field(...)
    message: str | None = Field(default=None)


class HealthResponse(BaseModel):
    status: ServiceStatus = Field(...)
    services: list[ServiceHealth] = Field(...)
