from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.order_detail_schema import OrderDetailCreate, OrderDetailResponse
from app.services.order_detail_service import OrderDetailService
from app.core.database import get_db  

router = APIRouter(prefix="/orders", tags=["Order Details"])

@router.post("/{order_id}/details", response_model=OrderDetailResponse)
def create_order_detail(order_id: int, detail_data: OrderDetailCreate, db: Session = Depends(get_db)):
    detail, error = OrderDetailService.create_detail(db, order_id, detail_data)
    if error:
        raise HTTPException(status_code=400, detail=error)
    return detail

@router.get("/{order_id}/details", response_model=list[OrderDetailResponse])
def get_order_details(order_id: int, db: Session = Depends(get_db)):
    return OrderDetailService.get_details_by_order(db, order_id)
