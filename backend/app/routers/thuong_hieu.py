"""Router Thương hiệu phía khách hàng.

Người phụ trách: Đạt
"""

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.core.response import chua_trien_khai

router = APIRouter(prefix="/thuong-hieu", tags=["Thương hiệu"])


@router.get("")
def danh_sach_thuong_hieu() -> JSONResponse:
    """Lấy toàn bộ thương hiệu."""
    return chua_trien_khai("Danh sách thương hiệu", "Đạt")
