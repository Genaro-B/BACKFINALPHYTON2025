from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class OrderDetail(Base):
    __tablename__ = "order_details"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, nullable=False)
    price_unit = Column(Float, nullable=False)   # ← AGREGAR ESTO
    subtotal = Column(Float, nullable=False)

    order = relationship("Order", back_populates="details")
    product = relationship("Product")
