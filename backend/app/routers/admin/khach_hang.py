"""Router Quản trị Khách hàng (xem danh sách, khóa/mở khóa tài khoản).

Người phụ trách: Vương
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import yeu_cau_quan_tri
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/quan-tri/khach-hang",
    tags=["Quản trị - Khách hàng"],
    dependencies=[Depends(yeu_cau_quan_tri)],
)


@router.get("")
def danh_sach_khach_hang() -> JSONResponse:
    """Lấy danh sách tài khoản khách hàng."""
    return chua_trien_khai("Quản trị danh sách khách hàng", "Vương")


@router.patch("/{nguoi_dung_id}/trang-thai")
def cap_nhat_trang_thai_khach_hang(nguoi_dung_id: int) -> JSONResponse:  # noqa: ARG001
    """Khóa hoặc mở khóa tài khoản khách hàng."""
    return chua_trien_khai("Khóa/mở khóa tài khoản khách hàng", "Vương")
