"""Router Địa chỉ giao hàng phía khách hàng.

Người phụ trách: Kim
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import lay_nguoi_dung_hien_tai
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/dia-chi",
    tags=["Địa chỉ"],
    dependencies=[Depends(lay_nguoi_dung_hien_tai)],
)


@router.get("")
def danh_sach_dia_chi() -> JSONResponse:
    """Lấy sổ địa chỉ giao hàng của người dùng."""
    return chua_trien_khai("Danh sách địa chỉ", "Kim")


@router.post("")
def them_dia_chi() -> JSONResponse:
    """Thêm địa chỉ giao hàng mới."""
    return chua_trien_khai("Thêm địa chỉ", "Kim")


@router.put("/{dia_chi_id}")
def cap_nhat_dia_chi(dia_chi_id: int) -> JSONResponse:  # noqa: ARG001
    """Cập nhật địa chỉ giao hàng."""
    return chua_trien_khai("Cập nhật địa chỉ", "Kim")


@router.delete("/{dia_chi_id}")
def xoa_dia_chi(dia_chi_id: int) -> JSONResponse:  # noqa: ARG001
    """Xóa địa chỉ giao hàng."""
    return chua_trien_khai("Xóa địa chỉ", "Kim")
