from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from src.models.base import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    items = Column(JSON, nullable=False)
    subtotal = Column(Float, nullable=False)
    discount = Column(Float, default=0)
    tax = Column(Float, nullable=False)
    total = Column(Float, nullable=False)
    payment_id = Column(String(100), nullable=True)
    status = Column(String(20), default="confirmed")
    cancel_reason = Column(String(500), nullable=True)
    created_at = Column(DateTime, server_default=func.now())
