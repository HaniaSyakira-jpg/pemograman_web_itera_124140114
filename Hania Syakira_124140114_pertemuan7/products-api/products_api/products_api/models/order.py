
from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Order(BaseModel):
    __tablename__ = 'orders'

    user_id = Column(
        Integer,
        ForeignKey('users.id'),
        nullable=False
    )
    product_name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)
    total_price = Column(Float, nullable=False)
    status = Column(String(30), default='pending')

    user = relationship('User', back_populates='orders')

    def __repr__(self):
        return f"<Order(product_name='{self.product_name}')>"
