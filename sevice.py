from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
import models as model
import schema

def create_response(status_code: int, message: str, error: str = None, data = None, path: str = None):
    content = {
        "status_code": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path
    }
    return JSONResponse(status_code=status_code, content=content)

def get_warehouse(db: Session, warehouse_id: int):
    db_warehouse = db.query(model.Warehouse).filter(model.Warehouse.id == warehouse_id).first()
    if not db_warehouse:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Warehouse with id {warehouse_id} not found"
        )
    return db_warehouse

def get_warehouses(db: Session, skip: int = 0, limit: int = 100):
    return db.query(model.Warehouse).offset(skip).limit(limit).all()

def create_warehouse(db: Session, warehouse: schema.WarehouseCreate):
    db_warehouse = model.Warehouse(
        warehouse_name=warehouse.warehouse_name,
        location=warehouse.location
    )
    db.add(db_warehouse)
    db.commit()
    db.refresh(db_warehouse)
    return db_warehouse

def get_package(db: Session, package_id: int):
    db_package = db.query(model.Package).filter(model.Package.id == package_id).first()
    if not db_package:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Package with id {package_id} not found"
        )
    return db_package

def get_packages(db: Session, skip: int = 0, limit: int = 100):
    return db.query(model.Package).offset(skip).limit(limit).all()

def create_package(db: Session, package: schema.PackageCreate):
    get_warehouse(db, package.warehouse_id)
    
    existing_pkg = db.query(model.Package).filter(model.Package.package_code == package.package_code).first()
    if existing_pkg:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Package with code '{package.package_code}' already exists"
        )
        
    db_package = model.Package(
        package_code=package.package_code,
        weight=package.weight,
        warehouse_id=package.warehouse_id
    )
    db.add(db_package)
    db.commit()
    db.refresh(db_package)
    return db_package

def get_waybill(db: Session, waybill_id: int):
    db_waybill = db.query(model.Waybill).filter(model.Waybill.id == waybill_id).first()
    if not db_waybill:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Waybill with id {waybill_id} not found"
        )
    return db_waybill

def get_waybills(db: Session, skip: int = 0, limit: int = 100):
    return db.query(model.Waybill).offset(skip).limit(limit).all()

def create_waybill(db: Session, waybill: schema.WaybillCreate):
    get_package(db, waybill.package_id)
    
    existing_waybill = db.query(model.Waybill).filter(model.Waybill.package_id == waybill.package_id).first()
    if existing_waybill:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Package with id {waybill.package_id} already has an assigned waybill"
        )
        
    db_waybill = model.Waybill(
        tracking_number=waybill.tracking_number,
        shipping_status=waybill.shipping_status,
        package_id=waybill.package_id
    )
    db.add(db_waybill)
    db.commit()
    db.refresh(db_waybill)
    return db_waybill

def get_truck(db: Session, truck_id: int):
    db_truck = db.query(model.Truck).filter(model.Truck.id == truck_id).first()
    if not db_truck:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Truck with id {truck_id} not found"
        )
    return db_truck

def get_trucks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(model.Truck).offset(skip).limit(limit).all()

def create_truck(db: Session, truck: schema.TruckCreate):
    db_truck = model.Truck(
        license_plate=truck.license_plate
    )
    db.add(db_truck)
    db.commit()
    db.refresh(db_truck)
    return db_truck

def assign_package_to_truck(db: Session, package_id: int, truck_id: int):
    db_package = get_package(db, package_id)
    db_truck = get_truck(db, truck_id)
    
    if db_truck in db_package.trucks:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Package {package_id} is already assigned to truck {truck_id}"
        )
        
    db_package.trucks.append(db_truck)
    db.commit()
    return db_package
