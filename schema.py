from pydantic import BaseModel
from typing import List, Optional

class WarehouseBase(BaseModel):
    warehouse_name: str
    location: str

class WarehouseCreate(WarehouseBase):
    pass

class WarehouseResponse(WarehouseBase):
    id: int

    class Config:
        orm_mode = True
        from_attributes = True

class PackageBase(BaseModel):
    package_code: str
    weight: float

class PackageCreate(PackageBase):
    warehouse_id: int

class PackageResponse(PackageBase):
    id: int
    warehouse_id: int

    class Config:
        orm_mode = True
        from_attributes = True

class WaybillBase(BaseModel):
    tracking_number: str
    shipping_status: str

class WaybillCreate(WaybillBase):
    package_id: int

class WaybillResponse(WaybillBase):
    id: int
    package_id: int

    class Config:
        orm_mode = True
        from_attributes = True

class TruckBase(BaseModel):
    license_plate: str

class TruckCreate(TruckBase):
    pass

class TruckResponse(TruckBase):
    id: int

    class Config:
        orm_mode = True
        from_attributes = True

class WarehouseDetailResponse(WarehouseResponse):
    packages: List[PackageResponse] = []

class WaybillDetailResponse(WaybillResponse):
    package: Optional[PackageResponse] = None

class TruckDetailResponse(TruckResponse):
    packages: List[PackageResponse] = []

class PackageDetailResponse(PackageResponse):
    warehouse: Optional[WarehouseResponse] = None
    waybill: Optional[WaybillResponse] = None
    trucks: List[TruckResponse] = []
