"""Router Quản trị Danh mục sản phẩm.

Người phụ trách: Đạt
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import yeu_cau_quan_tri
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/quan-tri/danh-muc",
    tags=["Quản trị - Danh mục"],
    dependencies=[Depends(yeu_cau_quan_tri)],
)


@router.get("")
def danh_sach_danh_muc_admin() -> JSONResponse:
    """Lấy danh sách danh mục cho trang quản trị."""
    return chua_trien_khai("Quản trị danh sách danh mục", "Đạt")


@router.post("")
def tao_danh_muc() -> JSONResponse:
    """Thêm danh mục mới."""
    return chua_trien_khai("Tạo danh mục", "Đạt")


@router.put("/{danh_muc_id}")
def cap_nhat_danh_muc(danh_muc_id: int) -> JSONResponse:  # noqa: ARG001
    """Cập nhật danh mục."""
    return chua_trien_khai("Cập nhật danh mục", "Đạt")


@router.delete("/{danh_muc_id}")
def xoa_danh_muc(danh_muc_id: int) -> JSONResponse:  # noqa: ARG001
    """Xóa danh mục."""
    return chua_trien_khai("Xóa danh mục", "Đạt")
