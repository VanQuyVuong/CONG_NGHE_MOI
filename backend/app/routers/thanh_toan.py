"""Router Thanh toán phía khách hàng (tạo phiên Stripe Checkout / kiểm tra trạng thái).

Người phụ trách: Vỹ
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import lay_nguoi_dung_hien_tai
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/thanh-toan",
    tags=["Thanh toán"],
    dependencies=[Depends(lay_nguoi_dung_hien_tai)],
)


@router.post("/tao-phien-stripe")
def tao_phien_stripe() -> JSONResponse:
    """Tạo phiên thanh toán Stripe Checkout cho đơn hàng."""
    return chua_trien_khai("Tạo phiên thanh toán Stripe", "Vỹ")


@router.get("/{don_hang_id}")
def trang_thai_thanh_toan(don_hang_id: int) -> JSONResponse:  # noqa: ARG001
    """Kiểm tra trạng thái thanh toán của đơn hàng."""
    return chua_trien_khai("Kiểm tra trạng thái thanh toán", "Vỹ")
