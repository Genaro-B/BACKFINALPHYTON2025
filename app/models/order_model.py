from sqlalchemy import Column, Integer, ForeignKey, String, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    status = Column(String, default="pendiente")
    date = Column(DateTime, default=datetime.utcnow)
    total = Column(Float, default=0)

    details = relationship("OrderDetail", back_populates="order", cascade="all, delete")
