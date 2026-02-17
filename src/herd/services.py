import uuid
from typing import List, Optional

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.herd.models import Herd
from src.herd.repositories import HerdRepository
from src.herd.schemas import HerdCreateSchema, HerdResponseSchema


class HerdService:
    def __init__(self, repository: HerdRepository, session: AsyncSession):
        self.repository = repository
        self.session = session

    async def create(self, data: HerdCreateSchema) -> HerdResponseSchema:
        instance = Herd.model_validate(data)
        instance = await self.repository.create(model=instance, session=self.session)
        return HerdResponseSchema.model_validate(instance)

    async def get(self, id: uuid.UUID, property_ids: Optional[List[uuid.UUID]] = None) -> HerdResponseSchema:
        instance = await self.repository.get(id=id, session=self.session, property_ids=property_ids)
        if not instance:
            raise HTTPException(status_code=404, detail="Herd not found")
        return HerdResponseSchema.model_validate(instance)

    async def list(self, property_ids: Optional[List[uuid.UUID]] = None) -> List[HerdResponseSchema]:
        instances = await self.repository.list(session=self.session, property_ids=property_ids)
        return [HerdResponseSchema.model_validate(instance) for instance in instances]
