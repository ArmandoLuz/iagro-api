import uuid

from sqlalchemy import Index
from sqlmodel import Field

from src.common.models import BaseModelMixin


class Property(BaseModelMixin, table=True):
    __tablename__ = "property"
    __table_args__ = (
        Index("ix_property_user_id_id", "user_id", "id"),
    )

    user_id: uuid.UUID = Field(...)
    name: str = Field(...)