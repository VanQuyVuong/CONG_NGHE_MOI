"""Router Quản trị Thương hiệu.

Người phụ trách: Đạt
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import yeu_cau_quan_tri
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/quan-tri/thuong-hieu",
    tags=["Quản trị - Thương hiệu"],
    dependencies=[Depends(yeu_cau_quan_tri)],
)


@router.get("")
def danh_sach_thuong_hieu_admin() -> JSONResponse:
    """Lấy danh sách thương hiệu cho trang quản trị."""
    return chua_trien_khai("Quản trị danh sách thương hiệu", "Đạt")


@router.post("")
def tao_thuong_hieu() -> JSONResponse:
    """Thêm thương hiệu mới."""
    return chua_trien_khai("Tạo thương hiệu", "Đạt")


@router.put("/{thuong_hieu_id}")
def cap_nhat_thuong_hieu(thuong_hieu_id: int) -> JSONResponse:  # noqa: ARG001
    """Cập nhật thương hiệu."""
    return chua_trien_khai("Cập nhật thương hiệu", "Đạt")


@router.delete("/{thuong_hieu_id}")
def xoa_thuong_hieu(thuong_hieu_id: int) -> JSONResponse:  # noqa: ARG001
    """Xóa thương hiệu."""
    return chua_trien_khai("Xóa thương hiệu", "Đạt")
