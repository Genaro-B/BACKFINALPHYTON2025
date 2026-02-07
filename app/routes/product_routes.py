from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.auth import admin_required
from app.services.product_service import ProductService
from app.schemas.product_schema import ProductCreate, Product

router = APIRouter(prefix="/products", tags=["Products"])


# ---------- PUBLICOS ----------

@router.get("/", response_model=list[Product])
def get_products(db: Session = Depends(get_db)):
    return ProductService.get_products(db)


@router.get("/{id}", response_model=Product)
def get_product(id: int, db: Session = Depends(get_db)):
    product = ProductService.get_product(db, id)
    if not product:
        raise HTTPException(404, "Product not found")
    return product


# ---------- SOLO ADMIN ----------

@router.post(
    "/", 
    response_model=Product, 
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(admin_required)]
)
def create_product(
    data: ProductCreate,
    db: Session = Depends(get_db)
):
    return ProductService.create_product(db, data)


@router.put(
    "/{id}",
    response_model=Product,
    dependencies=[Depends(admin_required)]
)
def update_product(
    id: int,
    data: ProductCreate,
    db: Session = Depends(get_db)
):
    updated = ProductService.update_product(db, id, data)
    if not updated:
        raise HTTPException(404, "Product not found")
    return updated


@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(admin_required)]
)
def delete_product(
    id: int,
    db: Session = Depends(get_db)
):
    ok = ProductService.delete_product(db, id)
    if not ok:
        raise HTTPException(404, "Product not found")
    return
