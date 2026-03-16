export class OrderService {
  private db: any;
  private paymentGateway: any;
  private notificationService: any;

  constructor(db: any, paymentGateway: any, notificationService: any) {
    this.db = db;
    this.paymentGateway = paymentGateway;
    this.notificationService = notificationService;
  }

  createOrder(userId: number, items: Array<{ product_id: number; quantity: number }>,
              couponCode?: string): { order_id: number; total: number; status: string } {
    if (!items || items.length === 0) {
      throw new Error("Order must have at least one item");
    }

    // Stok kontrolu
    for (const item of items) {
      const product = this.db.getProduct(item.product_id);
      if (!product) {
        throw new Error(`Product ${item.product_id} not found`);
      }
      if (product.stock < item.quantity) {
        throw new Error(`Insufficient stock for ${product.name}`);
      }
    }

    // Fiyat hesaplama
    let subtotal = 0;
    for (const item of items) {
      const product = this.db.getProduct(item.product_id);
      subtotal += product.price * item.quantity;
    }

    // Kupon uygulama
    let discount = 0;
    if (couponCode) {
      const coupon = this.db.getCoupon(couponCode);
      if (coupon && coupon.isValid()) {
        discount = subtotal * coupon.discountRate;
      }
    }

    const total = subtotal - discount;
    const tax = total * 0.18; // KDV
    const grandTotal = total + tax;

    // Odeme islemi
    const paymentResult = this.paymentGateway.charge({
      userId,
      amount: grandTotal,
      currency: "TRY",
    });

    if (!paymentResult.success) {
      throw new Error(`Payment failed: ${paymentResult.error}`);
    }

    // Siparis kaydi
    const order = this.db.createOrder({
      userId,
      items,
      subtotal,
      discount,
      tax,
      total: grandTotal,
      paymentId: paymentResult.transactionId,
    });

    // Stok guncelleme
    for (const item of items) {
      this.db.decreaseStock(item.product_id, item.quantity);
    }

    // Bildirim
    this.notificationService.sendOrderConfirmation({
      userId,
      orderId: order.id,
    });

    return {
      order_id: order.id,
      total: grandTotal,
      status: "confirmed",
    };
  }

  cancelOrder(orderId: number, reason: string): boolean {
    const order = this.db.getOrder(orderId);
    if (!order) {
      throw new Error("Order not found");
    }

    if (order.status === "cancelled") {
      throw new Error("Order already cancelled");
    }

    if (order.status === "shipped") {
      throw new Error("Cannot cancel shipped order");
    }

    // 24 saat kontrolu
    const hoursSinceCreation = (Date.now() - new Date(order.createdAt).getTime()) / (1000 * 60 * 60);
    if (hoursSinceCreation > 24) {
      throw new Error("Cannot cancel order after 24 hours");
    }

    // Iade islemi
    const refundResult = this.paymentGateway.refund({
      transactionId: order.paymentId,
      amount: order.total,
    });

    if (!refundResult.success) {
      throw new Error(`Refund failed: ${refundResult.error}`);
    }

    // Stok iadesi
    const items = typeof order.items === "string" ? JSON.parse(order.items) : order.items;
    for (const item of items) {
      this.db.increaseStock(item.product_id, item.quantity);
    }

    // Siparis durumu guncelleme
    this.db.updateOrderStatus(orderId, "cancelled", reason);

    // Bildirim
    this.notificationService.sendCancellationNotice({
      userId: order.userId,
      orderId,
      reason,
    });

    return true;
  }
}
