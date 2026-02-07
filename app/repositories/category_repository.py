from sqlalchemy.orm import Session
from app.models.category_model import Category
from app.schemas.category_schema import CategoryCreate

class CategoryRepository:

    @staticmethod
    def get_all(db: Session):
        return db.query(Category).all()

    @staticmethod
    def get_by_id(db: Session, category_id: int):
        return db.query(Category).filter(Category.id == category_id).first()

    @staticmethod
    def create(db: Session, data: CategoryCreate):
        new_category = Category(**data.dict())
        db.add(new_category)
        db.commit()
        db.refresh(new_category)
        return new_category

    @staticmethod
    def update(db: Session, category_id: int, data: CategoryCreate):
        category = CategoryRepository.get_by_id(db, category_id)
        if not category:
            return None

        for key, value in data.dict().items():
            setattr(category, key, value)

        db.commit()
        db.refresh(category)
        return category

    @staticmethod
    def delete(db: Session, category_id: int):
        category = CategoryRepository.get_by_id(db, category_id)
        if not category:
            return None

        db.delete(category)
        db.commit()
        return category
