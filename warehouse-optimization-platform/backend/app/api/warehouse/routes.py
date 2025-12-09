from fastapi import APIRouter
from app.api.warehouse.service import WarehouseService
from app.api.warehouse.schemas import CreateWarehouseSchema, UpdateNodeSchema

router = APIRouter(prefix="/warehouse", tags=["Warehouse"])

@router.post("/create")
def create_warehouse(data: CreateWarehouseSchema):
    return WarehouseService.create_warehouse(data)

@router.get("/{warehouseId}")
def get_warehouse(warehouseId: str):
    return WarehouseService.get_warehouse(warehouseId)

@router.put("/update-node")
def update_node(data: UpdateNodeSchema):
    return WarehouseService.update_node(data)
