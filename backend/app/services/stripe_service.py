"""Service tích hợp cổng thanh toán Stripe (Checkout Session & Webhook).

Người phụ trách: Vỹ
Lưu ý: Thiếu STRIPE_SECRET_KEY / STRIPE_WEBHOOK_SECRET thì server vẫn khởi động bình thường.
"""


class StripeService:
    """Khung tạo phiên Stripe Checkout (test mode) và xác thực chữ ký Webhook."""
