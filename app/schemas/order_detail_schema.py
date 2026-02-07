from __future__ import annotations
from pydantic import BaseModel, conint


class OrderDetailBase(BaseModel):
    product_id: int
    quantity: conint(gt=0)


class OrderDetailCreate(OrderDetailBase):
    pass


class OrderDetailResponse(OrderDetailBase):
    id: int
    order_id: int
    subtotal: float
    price_unit: float

    model_config = {
        "from_attributes": True
    }
