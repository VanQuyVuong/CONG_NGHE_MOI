"""Router Quản trị Đơn hàng.

Người phụ trách: Kim
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import yeu_cau_quan_tri
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/quan-tri/don-hang",
    tags=["Quản trị - Đơn hàng"],
    dependencies=[Depends(yeu_cau_quan_tri)],
)


@router.get("")
def danh_sach_don_hang_admin() -> JSONResponse:
    """Lấy toàn bộ đơn hàng của cửa hàng."""
    return chua_trien_khai("Quản trị danh sách đơn hàng", "Kim")


@router.get("/{don_hang_id}")
def chi_tiet_don_hang_admin(don_hang_id: int) -> JSONResponse:  # noqa: ARG001
    """Xem chi tiết một đơn hàng và thông tin thanh toán."""
    return chua_trien_khai("Quản trị chi tiết đơn hàng", "Kim")


@router.patch("/{don_hang_id}/trang-thai")
def cap_nhat_trang_thai_don_hang(don_hang_id: int) -> JSONResponse:  # noqa: ARG001
    """Cập nhật trạng thái đơn hàng (cho_xu_ly -> da_xac_nhan -> dang_giao -> hoan_thanh / da_huy)."""
    return chua_trien_khai("Cập nhật trạng thái đơn hàng", "Kim")
