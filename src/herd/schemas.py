import uuid

from pydantic import BaseModel, ConfigDict, Field


class HerdCreateSchema(BaseModel):
    name: str = Field(...)
    property_id: uuid.UUID = Field(...)


class HerdResponseSchema(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        arbitrary_types_allowed=True,
        populate_by_name=True,
        from_attributes=True,
    )

    id: uuid.UUID = Field(...)
    name: str = Field(...)
    property_id: uuid.UUID = Field(...)
