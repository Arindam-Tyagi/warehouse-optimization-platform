from pydantic import BaseModel

class CreateWarehouseSchema(BaseModel):
    name: str
    rows: int
    cols: int

class UpdateNodeSchema(BaseModel):
    warehouseId: str
    x: int
    y: int
    type: str
    zone: str
