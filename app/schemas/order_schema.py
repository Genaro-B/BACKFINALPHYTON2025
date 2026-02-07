from __future__ import annotations
from pydantic import BaseModel, Field
from typing import List


class OrderBase(BaseModel):
    client_id: int


class OrderCreate(OrderBase):
    pass


class OrderResponse(OrderBase):
    id: int
    status: str
    total: float
    details: List["OrderDetailResponse"] = Field(default_factory=list)

    model_config = {
        "from_attributes": True
    }


# 👇 IMPORT AL FINAL PARA EVITAR CICLO
from app.schemas.order_detail_schema import OrderDetailResponse
