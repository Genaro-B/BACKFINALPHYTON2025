from sqlalchemy.orm import Session
from app.models.order_detail_model import OrderDetail
from app.repositories.product_repository import ProductRepository
from app.repositories.order_repository import OrderRepository
from app.schemas.order_detail_schema import OrderDetailCreate


class OrderDetailService:

    @staticmethod
    def create_detail(db: Session, order_id: int, detail_data: OrderDetailCreate):

        # 1️⃣ Verificar que la orden exista
        order = OrderRepository.get_by_id(db, order_id)
        if not order:
            return None, "La orden no existe"

        # 2️⃣ Verificar que el producto exista
        product = ProductRepository.get_by_id(db, detail_data.product_id)
        if not product:
            return None, "El producto no existe"

        # 3️⃣ Calcular subtotal
        subtotal = product.price * detail_data.quantity

        # 4️⃣ Crear el detalle
        detail = OrderDetail(
            order_id=order_id,
            product_id=detail_data.product_id,
            quantity=detail_data.quantity,
            price_unit=product.price,
            subtotal=subtotal
        )

        try:
            # 5️⃣ Guardar detalle
            db.add(detail)

            # 6️⃣ Actualizar total de la orden
            order.total += subtotal

            # 7️⃣ Confirmar cambios
            db.commit()

            # 8️⃣ Refrescar datos
            db.refresh(detail)
            db.refresh(order)

            return detail, None

        except Exception as e:
            # 🔴 ESTO ES LO QUE TE FALTABA
            db.rollback()
            return None, "Error al crear el detalle de la orden"