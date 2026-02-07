import time
from sqlalchemy.orm import Session
from app.models.product_model import Product
from app.schemas.product_schema import ProductCreate
from app.core.metrics import track_db_call


class ProductRepository:

    @staticmethod
    def get_all(db: Session):
        start = time.time()

        products = db.query(Product).all()

        track_db_call(start)
        return products

    @staticmethod
    def get_by_id(db: Session, id: int):
        start = time.time()

        product = db.query(Product).filter(Product.id == id).first()

        track_db_call(start)
        return product

    @staticmethod
    def create(db: Session, data: ProductCreate):
        new_product = Product(**data.dict())
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return new_product

    @staticmethod
    def update(db: Session, id: int, data: ProductCreate):
        product = db.query(Product).filter(Product.id == id).first()
        if not product:
            return None

        for key, value in data.dict().items():
            setattr(product, key, value)

        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def delete(db: Session, id: int):
        product = db.query(Product).filter(Product.id == id).first()
        if not product:
            return False

        db.delete(product)
        db.commit()
        return True
