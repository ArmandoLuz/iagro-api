from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.db import get_async_session
from src.auth.middlewares import get_auth_context
from src.auth.schemas import AuthContext
from src.herd.controllers import HerdController
from src.herd.repositories import HerdRepository
from src.herd.services import HerdService


def _build_repository() -> HerdRepository:
    return HerdRepository()


def _build_service(
    session: AsyncSession = Depends(get_async_session),
    repository: HerdRepository = Depends(_build_repository),
) -> HerdService:
    return HerdService(repository=repository, session=session)


def herd_dependency(
    context: AuthContext = Depends(get_auth_context),
    service: HerdService = Depends(_build_service),
) -> HerdController:
    return HerdController(service=service, context=context)
