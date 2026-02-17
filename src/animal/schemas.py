import uuid

from pydantic import BaseModel, Field, ConfigDict


class AnimalCreateSchema(BaseModel):
    name: str = Field(...)
    property_id: uuid.UUID = Field(...)
    herd_id: uuid.UUID = Field(...)

class AnimalResponseSchema(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        arbitrary_types_allowed=True,
        populate_by_name=True,
        from_attributes=True,
    )

    id: uuid.UUID = Field(...)
    name: str = Field(...)
    property_id: uuid.UUID = Field(...)
    herd_id: uuid.UUID = Field(...)