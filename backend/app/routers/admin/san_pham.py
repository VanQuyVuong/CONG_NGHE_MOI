"""Router Quản trị Sản phẩm, Biến thể, Hình ảnh và Kho.

Người phụ trách: Đạt
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import yeu_cau_quan_tri
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/quan-tri/san-pham",
    tags=["Quản trị - Sản phẩm"],
    dependencies=[Depends(yeu_cau_quan_tri)],
)


@router.get("")
def danh_sach_san_pham_admin() -> JSONResponse:
    """Lấy toàn bộ sản phẩm (bao gồm cả sản phẩm đang ẩn)."""
    return chua_trien_khai("Quản trị danh sách sản phẩm", "Đạt")


@router.post("")
def tao_san_pham() -> JSONResponse:
    """Tạo sản phẩm mới kèm biến thể."""
    return chua_trien_khai("Tạo sản phẩm", "Đạt")


@router.put("/{san_pham_id}")
def cap_nhat_san_pham(san_pham_id: int) -> JSONResponse:  # noqa: ARG001
    """Cập nhật thông tin sản phẩm, biến thể, tồn kho."""
    return chua_trien_khai("Cập nhật sản phẩm", "Đạt")


@router.delete("/{san_pham_id}")
def an_san_pham(san_pham_id: int) -> JSONResponse:  # noqa: ARG001
    """Ẩn sản phẩm (soft delete qua dang_hoat_dong = false)."""
    return chua_trien_khai("Ẩn sản phẩm", "Đạt")
