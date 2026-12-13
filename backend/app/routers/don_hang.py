"""Router Đơn hàng phía khách hàng (đặt hàng, xem lịch sử, hủy đơn).

Người phụ trách: Kim
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import lay_nguoi_dung_hien_tai
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/don-hang",
    tags=["Đơn hàng"],
    dependencies=[Depends(lay_nguoi_dung_hien_tai)],
)


@router.get("")
def danh_sach_don_hang() -> JSONResponse:
    """Xem lịch sử đơn hàng của người dùng hiện tại."""
    return chua_trien_khai("Danh sách đơn hàng của tôi", "Kim")


@router.post("")
def tao_don_hang() -> JSONResponse:
    """Tạo đơn hàng mới từ giỏ hàng."""
    return chua_trien_khai("Đặt hàng", "Kim")


@router.get("/{don_hang_id}")
def chi_tiet_don_hang(don_hang_id: int) -> JSONResponse:  # noqa: ARG001
    """Xem chi tiết một đơn hàng."""
    return chua_trien_khai("Chi tiết đơn hàng", "Kim")


@router.post("/{don_hang_id}/huy")
def huy_don_hang(don_hang_id: int) -> JSONResponse:  # noqa: ARG001
    """Hủy đơn hàng khi đang ở trạng thái chờ xử lý."""
    return chua_trien_khai("Hủy đơn hàng", "Kim")
