from datetime import datetime, timezone
from typing import List
from beanie import Document, PydanticObjectId
from pydantic import BaseModel, Field, ConfigDict
from pydantic.alias_generators import to_camel

class PythonicBaseModel(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True
    )

class FurnitureItem(PythonicBaseModel):
    id: str
    name: str
    company: str
    x: float
    y: float
    width: float
    height: float
    rotation: float = 0.0

class Layout(Document):
    user_id: PydanticObjectId = Field(alias="userId")
    name: str
    room_width: float = Field(alias="roomWidth")
    room_height: float = Field(alias="roomHeight")
    furniture: List[FurnitureItem] = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    class Settings:
        name = "layouts"