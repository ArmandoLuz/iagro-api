import uuid
from typing import List, Optional

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.animal.models import Animal
from src.animal.repositories import AnimalRepository
from src.animal.schemas import AnimalCreateSchema, AnimalResponseSchema

class AnimalService:
    def __init__(self, repository: AnimalRepository, session: AsyncSession):
        self.repository = repository
        self.session = session


    async def create(self, data: AnimalCreateSchema) -> AnimalResponseSchema:
        instance = Animal.model_validate(data)
        instance = await self.repository.create(model=instance, session=self.session)

        return AnimalResponseSchema.model_validate(instance)

    async def get(self, id: uuid.UUID, property_ids: Optional[List[uuid.UUID]] = None) -> AnimalResponseSchema:
        instance = await self.repository.get(id=id, property_ids=property_ids, session=self.session)
        if not instance:
            raise HTTPException(status_code=404, detail="Animal not found")

        return AnimalResponseSchema.model_validate(instance)

    async def list(self, property_ids: Optional[List[uuid.UUID]] = None) -> List[AnimalResponseSchema]:
        instances = await self.repository.list(property_ids=property_ids, session=self.session)
        return [AnimalResponseSchema.model_validate(instance) for instance in instances]