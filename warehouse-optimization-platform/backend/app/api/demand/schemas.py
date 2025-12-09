from pydantic import BaseModel

class DemandUploadResponse(BaseModel):
    totalProducts: int
    highDemand: int
    mediumDemand: int
    lowDemand: int
    