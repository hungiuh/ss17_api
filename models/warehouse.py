from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .base import Base

class Warehouse(Base):
    __tablename__ = 'warehouses'

    id = Column(Integer, primary_key=True, autoincrement=True)
    warehouse_name = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)

    packages = relationship(
        'Package',
        back_populates='warehouse'
    )

    def __repr__(self):
        return f"<Warehouse(id={self.id}, name='{self.warehouse_name}', location='{self.location}')>"
