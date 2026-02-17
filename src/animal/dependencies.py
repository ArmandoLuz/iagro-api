from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.db import get_async_session
from src.animal.controllers import AnimalControllers
from src.animal.repositories import AnimalRepository
from src.animal.services import AnimalService
from src.auth.middlewares import get_auth_context
from src.auth.schemas import AuthContext


def _build_service(
    animal_repository: AnimalRepository = Depends(AnimalRepository),
    session: AsyncSession = Depends(get_async_session)
) -> AnimalService:
    return AnimalService(repository=animal_repository, session=session)


def animal_dependency(
    context: AuthContext = Depends(get_auth_context),
    service: AnimalService = Depends(_build_service)
) -> AnimalControllers:
    return AnimalControllers(service=service, context=context)
