import uuid
from typing import List

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.property.models import Property
from src.property.repositories import PropertyRepository
from src.property.schemas import PropertyCreateSchema, PropertyResponseSchema


class PropertyService:
    def __init__(self, repository: PropertyRepository, session: AsyncSession):
        self.repository = repository
        self.session = session

    async def create(self, data: PropertyCreateSchema) -> PropertyResponseSchema:
        instance = Property.model_validate(data)
        instance = await self.repository.create(model=instance, session=self.session)
        return PropertyResponseSchema.model_validate(instance)

    async def get_by_user_id(self, id: uuid.UUID, user_id: uuid.UUID) -> PropertyResponseSchema:
        instance = await self.repository.get_by_user_id(id=id, user_id=user_id, session=self.session)
        if not instance:
            raise HTTPException(status_code=404, detail="Property not found")
        return PropertyResponseSchema.model_validate(instance)

    async def get(self, id: uuid.UUID) -> PropertyResponseSchema:
        instance = await self.repository.get(id=id, session=self.session)
        if not instance:
            raise HTTPException(status_code=404, detail="Property not found")
        return PropertyResponseSchema.model_validate(instance)

    async def list(self, user_id: uuid.UUID) -> List[PropertyResponseSchema]:
        instances = await self.repository.list_by_user_id(user_id=user_id, session=self.session)
        return [PropertyResponseSchema.model_validate(instance) for instance in instances]

    async def list_all(self) -> List[PropertyResponseSchema]:
        instances = await self.repository.list_all(session=self.session)
        return [PropertyResponseSchema.model_validate(instance) for instance in instances]
