from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from typing import List

from database import engine, get_db
import models as model
import schema
import sevice
from exception import register_exception_handlers

try:
    import pymysql
    conn = pymysql.connect(host="localhost", user="root", password="123456", port=3306)
    with conn.cursor() as cursor:
        cursor.execute("CREATE DATABASE IF NOT EXISTS data12 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
    conn.close()
except Exception:
    pass

model.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Logistics Management API",
    description="API hệ thống quản trị logistics quốc tế bao gồm Nhà kho, Kiện hàng, Vận đơn và Xe tải.",
    version="1.0.0"
)

register_exception_handlers(app)

@app.post("/warehouses", response_model=schema.WarehouseResponse, status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse: schema.WarehouseCreate, db: Session = Depends(get_db)):
    return sevice.create_warehouse(db=db, warehouse=warehouse)

@app.get("/warehouses", response_model=List[schema.WarehouseResponse])
def read_warehouses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return sevice.get_warehouses(db=db, skip=skip, limit=limit)

@app.get("/warehouses/{warehouse_id}", response_model=schema.WarehouseDetailResponse)
def read_warehouse(warehouse_id: int, db: Session = Depends(get_db)):
    return sevice.get_warehouse(db=db, warehouse_id=warehouse_id)

@app.post("/packages", response_model=schema.PackageResponse, status_code=status.HTTP_201_CREATED)
def create_package(package: schema.PackageCreate, db: Session = Depends(get_db)):
    return sevice.create_package(db=db, package=package)

@app.get("/packages", response_model=List[schema.PackageResponse])
def read_packages(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return sevice.get_packages(db=db, skip=skip, limit=limit)

@app.get("/packages/{package_id}", response_model=schema.PackageDetailResponse)
def read_package(package_id: int, db: Session = Depends(get_db)):
    return sevice.get_package(db=db, package_id=package_id)

@app.post("/waybills", response_model=schema.WaybillResponse, status_code=status.HTTP_201_CREATED)
def create_waybill(waybill: schema.WaybillCreate, db: Session = Depends(get_db)):
    return sevice.create_waybill(db=db, waybill=waybill)

@app.get("/waybills", response_model=List[schema.WaybillResponse])
def read_waybills(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return sevice.get_waybills(db=db, skip=skip, limit=limit)

@app.get("/waybills/{waybill_id}", response_model=schema.WaybillDetailResponse)
def read_waybill(waybill_id: int, db: Session = Depends(get_db)):
    return sevice.get_waybill(db=db, waybill_id=waybill_id)

@app.post("/trucks", response_model=schema.TruckResponse, status_code=status.HTTP_201_CREATED)
def create_truck(truck: schema.TruckCreate, db: Session = Depends(get_db)):
    return sevice.create_truck(db=db, truck=truck)

@app.get("/trucks", response_model=List[schema.TruckResponse])
def read_trucks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return sevice.get_trucks(db=db, skip=skip, limit=limit)

@app.get("/trucks/{truck_id}", response_model=schema.TruckDetailResponse)
def read_truck(truck_id: int, db: Session = Depends(get_db)):
    return sevice.get_truck(db=db, truck_id=truck_id)

@app.post("/packages/{package_id}/assign-truck/{truck_id}", response_model=schema.PackageDetailResponse)
def assign_package_to_truck(package_id: int, truck_id: int, db: Session = Depends(get_db)):
    return sevice.assign_package_to_truck(db=db, package_id=package_id, truck_id=truck_id)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
