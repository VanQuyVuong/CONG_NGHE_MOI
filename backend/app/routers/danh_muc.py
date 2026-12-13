"""Router Danh mục sản phẩm phía khách hàng.

Người phụ trách: Đạt
"""

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.core.response import chua_trien_khai

router = APIRouter(prefix="/danh-muc", tags=["Danh mục"])


@router.get("")
def danh_sach_danh_muc() -> JSONResponse:
    """Lấy toàn bộ danh mục sản phẩm."""
    return chua_trien_khai("Danh sách danh mục", "Đạt")
