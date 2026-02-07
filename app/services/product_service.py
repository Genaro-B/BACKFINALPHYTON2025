from sqlalchemy.orm import Session
from app.repositories.product_repository import ProductRepository
from app.schemas.product_schema import ProductCreate

class ProductService:

    @staticmethod
    def get_products(db: Session):
        return ProductRepository.get_all(db)

    @staticmethod
    def get_product(db: Session, id: int):
        return ProductRepository.get_by_id(db, id)

    @staticmethod
    def create_product(db: Session, data: ProductCreate):
        return ProductRepository.create(db, data)

    @staticmethod
    def update_product(db: Session, id: int, data: ProductCreate):
        return ProductRepository.update(db, id, data)

    @staticmethod
    def delete_product(db: Session, id: int):
        return ProductRepository.delete(db, id)
