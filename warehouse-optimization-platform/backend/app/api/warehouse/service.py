import uuid
from app.models.warehouse_model import Node
from app.core.database import db

class WarehouseService:

    @staticmethod
    def create_warehouse(data):
        warehouse_id = str(uuid.uuid4())

        # Build grid
        layout = []
        for x in range(data.rows):
            for y in range(data.cols):
                layout.append(Node(x=x, y=y).dict())

        warehouse = {
            "warehouseId": warehouse_id,
            "name": data.name,
            "rows": data.rows,
            "cols": data.cols,
            "layout": layout
        }

        db["warehouses"].insert_one(warehouse)

        return {"warehouseId": warehouse_id, "message": "Warehouse created"}

    @staticmethod
    def get_warehouse(warehouse_id: str):
        warehouse = db["warehouses"].find_one({"warehouseId": warehouse_id}, {"_id": 0})
        return warehouse

    @staticmethod
    def update_node(data):
        db["warehouses"].update_one(
            {"warehouseId": data.warehouseId, "layout.x": data.x, "layout.y": data.y},
            {"$set": {
                "layout.$.type": data.type,
                "layout.$.zone": data.zone
            }}
        )

        return {"message": "Node updated"}
