"""Router Sản phẩm phía khách hàng (xem danh sách, tìm kiếm, lọc, chi tiết).

Người phụ trách: Đạt
"""

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.core.response import chua_trien_khai

router = APIRouter(prefix="/san-pham", tags=["Sản phẩm"])


@router.get("")
def danh_sach_san_pham() -> JSONResponse:
    """Lấy danh sách sản phẩm kèm lọc theo danh mục, thương hiệu, khoảng giá, giảm giá."""
    return chua_trien_khai("Danh sách sản phẩm", "Đạt")


@router.get("/{slug}")
def chi_tiet_san_pham(slug: str) -> JSONResponse:  # noqa: ARG001
    """Xem chi tiết sản phẩm theo slug kèm các biến thể và hình ảnh."""
    return chua_trien_khai("Chi tiết sản phẩm", "Đạt")
