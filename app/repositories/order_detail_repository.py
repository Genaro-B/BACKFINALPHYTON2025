from sqlalchemy.orm import Session
from app.models.order_detail_model import OrderDetail
from app.models.product_model import Product

class OrderDetailRepository:

    @staticmethod
    def create(db: Session, order_id: int, product_id: int, quantity: int):
        # Buscar producto para obtener el precio
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            return None, "Producto no encontrado"

        subtotal = product.price * quantity

        detail = OrderDetail(
            order_id=order_id,
            product_id=product_id,
            quantity=quantity,
            subtotal=subtotal
        )

        db.add(detail)
        db.commit()
        db.refresh(detail)

        return detail, None
