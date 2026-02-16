import uuid

from pydantic import BaseModel, Field, ConfigDict


class PropertyCreateSchema(BaseModel):
    name: str = Field(...)
    user_id: uuid.UUID = Field(...)


class PropertyResponseSchema(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        arbitrary_types_allowed=True,
        populate_by_name=True,
        from_attributes=True,
    )

    id: uuid.UUID = Field(...)
    name: str = Field(...)
    user_id: uuid.UUID = Field(...)
