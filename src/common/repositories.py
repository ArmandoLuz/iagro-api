import uuid
from typing import TypeVar, List, Optional

from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select

from src.common.models import BaseModelMixin, BaseModelPropertyAssociated

ModelType = TypeVar("ModelType", bound=BaseModelMixin)


class BaseRepository:
    def __init__(self, model=ModelType):
        self.model = model


    async def create(self, model: ModelType, session: AsyncSession):
        session.add(model)
        await session.flush()
        await session.refresh(model)

        return model

    async def get(
        self,
        id: uuid.UUID,
        session: AsyncSession,
        property_ids: Optional[List[uuid.UUID]] = None
    ) -> ModelType:
        statement = select(self.model).where(self.model.id == id)

        if issubclass(self.model, BaseModelPropertyAssociated) and property_ids is not None:
            statement = statement.where(self.model.property_id.in_(property_ids))

        record = await session.execute(statement)
        return record.scalar_one_or_none()

    async def list(
        self,
        session: AsyncSession,
        property_ids: Optional[List[uuid.UUID]] = None
    ) -> List[ModelType]:
        statement = select(self.model)

        if issubclass(self.model, BaseModelPropertyAssociated) and property_ids is not None:
            statement = statement.where(self.model.property_id.in_(property_ids))

        results = await session.scalars(statement)
        return results.unique().all()