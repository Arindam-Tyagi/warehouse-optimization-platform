from fastapi import FastAPI
from app.api.warehouse.routes import router as warehouse_router

app = FastAPI(title="Warehouse Optimization Backend")

# Register Routers
app.include_router(warehouse_router)

@app.get("/")
def root():
    return {"message": "Warehouse Optimization API is running"}
