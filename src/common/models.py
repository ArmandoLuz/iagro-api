from datetime import datetime, UTC
import uuid

from sqlalchemy import Index, func, text
from sqlalchemy.orm import declared_attr
from sqlalchemy.types import TIMESTAMP
from sqlmodel import SQLModel, Field


class BaseModelMixin(SQLModel):
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        index=True,
    )
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_type=TIMESTAMP(timezone=True), # Type: ignore
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP"),
        },
        nullable=False,
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_type=TIMESTAMP(timezone=True), # Type: ignore
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP"),
            "onupdate": func.now(),
        },
        nullable=False,
    )


class BaseModelPropertyAssociated(BaseModelMixin):
    @declared_attr
    def __table_args__(cls):
        return (
            Index(f"ix_{cls.__tablename__}_id_property_id", "id", "property_id"),
        )

    property_id: uuid.UUID = Field(...)