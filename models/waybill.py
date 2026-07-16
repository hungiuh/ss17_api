from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class Waybill(Base):
    __tablename__ = 'waybills'

    id = Column(Integer, primary_key=True, autoincrement=True)
    tracking_number = Column(String(100), nullable=False)
    shipping_status = Column(String(50), nullable=False)
    package_id = Column(Integer, ForeignKey('packages.id'), unique=True, nullable=False)

    package = relationship(
        'Package',
        back_populates='waybill'
    )

    def __repr__(self):
        return f"<Waybill(id={self.id}, tracking_number='{self.tracking_number}', status='{self.shipping_status}')>"
