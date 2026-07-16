from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base
from .association import package_truck

class Package(Base):
    __tablename__ = 'packages'

    id = Column(Integer, primary_key=True, autoincrement=True)
    package_code = Column(String(100), unique=True, nullable=False)
    weight = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey('warehouses.id'), nullable=False)

    warehouse = relationship(
        'Warehouse',
        back_populates='packages'
    )

    waybill = relationship(
        'Waybill',
        back_populates='package',
        uselist=False
    )

    trucks = relationship(
        'Truck',
        secondary=package_truck,
        back_populates='packages'
    )

    def __repr__(self):
        return f"<Package(id={self.id}, code='{self.package_code}', weight={self.weight})>"
