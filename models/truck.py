from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .base import Base
from .association import package_truck

class Truck(Base):
    __tablename__ = 'trucks'

    id = Column(Integer, primary_key=True, autoincrement=True)
    license_plate = Column(String(50), nullable=False)

    packages = relationship(
        'Package',
        secondary=package_truck,
        back_populates='trucks'
    )

    def __repr__(self):
        return f"<Truck(id={self.id}, license_plate='{self.license_plate}')>"
