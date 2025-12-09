from pydantic import BaseModel

class Product(BaseModel):
    productId: str
    name: str
    demand: int       # raw demand number
    demandClass: str  # high | medium | low
    frequency: float  # 0-1 normalized demand
