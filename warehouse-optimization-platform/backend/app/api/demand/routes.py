from fastapi import APIRouter, UploadFile, File, HTTPException
from app.api.demand.service import DemandService

router = APIRouter(prefix="/demand", tags=["Demand"])

@router.post("/upload")
async def upload_demand_csv(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(400, "Only CSV files allowed")

    return await DemandService.process_csv(file)
