from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.order_schema import OrderCreate, OrderResponse
from app.services.order_service import OrderService
from app.core.database import get_db


router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/", response_model=OrderResponse)
def create_order(order_data: OrderCreate, db: Session = Depends(get_db)):
    order, error = OrderService.create_order(db, order_data)
    if error:
        raise HTTPException(status_code=400, detail=error)
    return order

@router.get("/", response_model=list[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return OrderService.get_orders(db)

@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):
    order = OrderService.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Orden no encontrada")
    return order

@router.delete("/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db)):
    ok, error = OrderService.delete_order(db, order_id)
    if error:
        raise HTTPException(status_code=404, detail=error)
    return {"message": "Orden eliminada correctamente"}

