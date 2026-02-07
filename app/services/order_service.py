from sqlalchemy.orm import Session
from app.models.order_model import Order
from app.repositories.order_repository import OrderRepository


class OrderService:

    @staticmethod
    def create_order(db: Session, data):

        # Crear orden sin detalles
        order = Order(client_id=data.client_id, total=0, status="pendiente")

        db.add(order)
        db.commit()
        db.refresh(order)

        return order

    @staticmethod
    def get_orders(db: Session):
        return OrderRepository.get_all(db)

    @staticmethod
    def get_order(db: Session, order_id: int):
        return OrderRepository.get_by_id(db, order_id)

    @staticmethod
    def delete_order(db: Session, order_id: int):
        order = OrderRepository.get_by_id(db, order_id)
        if not order:
            return None
        OrderRepository.delete(db, order)
        return True
