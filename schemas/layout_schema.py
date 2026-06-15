from typing import List
from models.layout_model import PythonicBaseModel, FurnitureItem

class SaveLayoutSchema(PythonicBaseModel):
    name: str
    room_width: float 
    room_height: float 
    furniture: List[FurnitureItem]