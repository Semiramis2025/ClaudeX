from datetime import datetime, timedelta
from typing import Optional
from decimal import Decimal


class OrderService:
    def __init__(self, db, payment_gateway, notification_service):
        self.db = db
        self.payment_gateway = payment_gateway
        self.notification_service = notification_service

    def create_order(self, user_id: int, items: list[dict],
                     coupon_code: Optional[str] = None) -> dict:
        """Yeni sipariş oluşturur."""
        if not items:
            raise ValueError("Order must have at least one item")

        # Stok kontrolü
        for item in items:
            product = self.db.get_product(item["product_id"])
            if not product:
                raise ValueError(f"Product {item['product_id']} not found")
            if product.stock < item["quantity"]:
                raise ValueError(
                    f"Insufficient stock for {product.name}"
                )

        # Fiyat hesaplama
        subtotal = Decimal("0")
        for item in items:
            product = self.db.get_product(item["product_id"])
            subtotal += Decimal(str(product.price)) * item["quantity"]

        # Kupon uygulama
        discount = Decimal("0")
        if coupon_code:
            coupon = self.db.get_coupon(coupon_code)
            if coupon and coupon.is_valid():
                discount = subtotal * Decimal(str(coupon.discount_rate))

        total = subtotal - discount
        tax = total * Decimal("0.18")  # KDV
        grand_total = total + tax

        # Ödeme işlemi
        payment_result = self.payment_gateway.charge(
            user_id=user_id,
            amount=float(grand_total),
            currency="TRY"
        )

        if not payment_result.success:
            raise RuntimeError(
                f"Payment failed: {payment_result.error}"
            )

        # Sipariş kaydı
        order = self.db.create_order(
            user_id=user_id,
            items=items,
            subtotal=float(subtotal),
            discount=float(discount),
            tax=float(tax),
            total=float(grand_total),
            payment_id=payment_result.transaction_id,
        )

        # Stok güncelleme
        for item in items:
            self.db.decrease_stock(
                item["product_id"], item["quantity"]
            )

        # Bildirim
        self.notification_service.send_order_confirmation(
            user_id=user_id,
            order_id=order.id
        )

        return {
            "order_id": order.id,
            "total": float(grand_total),
            "status": "confirmed"
        }

    def cancel_order(self, order_id: int, reason: str) -> bool:
        """Siparişi iptal eder. 24 saat içindeki siparişler
        iptal edilebilir."""
        order = self.db.get_order(order_id)
        if not order:
            raise ValueError("Order not found")

        if order.status == "cancelled":
            raise ValueError("Order already cancelled")

        if order.status == "shipped":
            raise ValueError("Cannot cancel shipped order")

        # 24 saat kontrolü
        if datetime.now() - order.created_at > timedelta(hours=24):
            raise ValueError(
                "Cannot cancel order after 24 hours"
            )

        # İade işlemi
        refund_result = self.payment_gateway.refund(
            transaction_id=order.payment_id,
            amount=order.total
        )

        if not refund_result.success:
            raise RuntimeError(
                f"Refund failed: {refund_result.error}"
            )

        # Stok iadesi
        for item in order.items:
            self.db.increase_stock(
                item["product_id"], item["quantity"]
            )

        # Sipariş durumu güncelleme
        self.db.update_order_status(
            order_id, "cancelled", reason
        )

        # Bildirim
        self.notification_service.send_cancellation_notice(
            user_id=order.user_id,
            order_id=order_id,
            reason=reason
        )

        return True
