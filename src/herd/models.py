from sqlmodel import Field

from src.common.models import BaseModelPropertyAssociated


class Herd(BaseModelPropertyAssociated, table=True):
    __tablename__ = "herd"

    name: str = Field(...)
