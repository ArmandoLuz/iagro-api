import uuid
from typing import List

from sqlalchemy import and_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select

from src.common.repositories import BaseRepository
from src.property.models import Property


class PropertyRepository(BaseRepository):
    def __init__(self):
        super().__init__(model=Property)

    async def get_by_user_id(self, id: uuid.UUID, user_id: uuid.UUID, session: AsyncSession) -> Property:
        statement = select(self.model).where(
            and_(
                self.model.id == id,
                self.model.user_id == user_id
            )
        )

        record = await session.execute(statement)
        return record.scalar_one_or_none()

    async def list_by_user_id(self, user_id: uuid.UUID, session: AsyncSession) -> List[Property]:
        statement = select(self.model).where(self.model.user_id == user_id)

        results = await session.execute(statement)
        return results.scalars().all()

    async def list_all(self, session: AsyncSession) -> List[Property]:
        statement = select(self.model)

        results = await session.execute(statement)
        return results.scalars().all()