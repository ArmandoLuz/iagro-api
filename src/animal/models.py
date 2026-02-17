import uuid

from sqlmodel import Field

from src.common.models import BaseModelPropertyAssociated


class Animal(BaseModelPropertyAssociated, table=True):
    __tablename__ = "animal"

    name: str = Field(...)
    herd_id: uuid.UUID = Field(...)