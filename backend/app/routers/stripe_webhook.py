"""Router nhận Webhook từ Stripe (không yêu cầu JWT, xác thực bằng Stripe-Signature).

Người phụ trách: Vỹ
"""

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.core.response import chua_trien_khai

router = APIRouter(prefix="/stripe-webhook", tags=["Stripe Webhook"])


@router.post("")
def nhan_stripe_webhook() -> JSONResponse:
    """Nhận sự kiện webhook từ Stripe để cập nhật bảng thanh_toan."""
    return chua_trien_khai("Nhận Stripe Webhook", "Vỹ")
