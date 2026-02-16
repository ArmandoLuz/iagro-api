from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.db import get_async_session
from src.auth.middlewares import get_auth_context
from src.auth.schemas import AuthContext
from src.property.controllers import PropertyController
from src.property.repositories import PropertyRepository
from src.property.services import PropertyService


def _build_repository() -> PropertyRepository:
    return PropertyRepository()


def _build_service(
    session: AsyncSession = Depends(get_async_session),
    repository: PropertyRepository = Depends(_build_repository),
) -> PropertyService:
    return PropertyService(repository=repository, session=session)


def property_dependency(
    context: AuthContext = Depends(get_auth_context),
    service: PropertyService = Depends(_build_service),
) -> PropertyController:
    return PropertyController(service=service, context=context)
