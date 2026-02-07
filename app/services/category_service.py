from sqlalchemy.orm import Session
from app.repositories.category_repository import CategoryRepository
from app.schemas.category_schema import CategoryCreate

class CategoryService:

    @staticmethod
    def get_categories(db: Session):
        return CategoryRepository.get_all(db)

    @staticmethod
    def get_category(db: Session, category_id: int):
        return CategoryRepository.get_by_id(db, category_id)

    @staticmethod
    def create_category(db: Session, data: CategoryCreate):
        return CategoryRepository.create(db, data)

    @staticmethod
    def update_category(db: Session, category_id: int, data: CategoryCreate):
        return CategoryRepository.update(db, category_id, data)

    @staticmethod
    def delete_category(db: Session, category_id: int):
        return CategoryRepository.delete(db, category_id)
