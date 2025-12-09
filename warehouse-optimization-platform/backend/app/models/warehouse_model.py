from pydantic import BaseModel
from typing import List

class Node(BaseModel):
    x: int
    y: int
    type: str = "empty"      # empty | shelf | obstacle | path
    zone: str = "none"       # none | fast | medium | slow
    accessible: bool = True  # based on type, but adjustable

class Warehouse(BaseModel):
    warehouseId: str
    name: str
    rows: int
    cols: int
    layout: List[Node]
