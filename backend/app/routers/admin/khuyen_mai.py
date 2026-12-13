"""Router Quản trị Khuyến mãi.

Người phụ trách: Đạt
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import yeu_cau_quan_tri
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/quan-tri/khuyen-mai",
    tags=["Quản trị - Khuyến mãi"],
    dependencies=[Depends(yeu_cau_quan_tri)],
)


@router.get("")
def danh_sach_khuyen_mai() -> JSONResponse:
    """Lấy danh sách các đợt khuyến mãi."""
    return chua_trien_khai("Quản trị danh sách khuyến mãi", "Đạt")


@router.post("")
def tao_khuyen_mai() -> JSONResponse:
    """Tạo đợt khuyến mãi mới."""
    return chua_trien_khai("Tạo khuyến mãi", "Đạt")


@router.put("/{khuyen_mai_id}")
def cap_nhat_khuyen_mai(khuyen_mai_id: int) -> JSONResponse:  # noqa: ARG001
    """Cập nhật đợt khuyến mãi và danh sách biến thể áp dụng."""
    return chua_trien_khai("Cập nhật khuyến mãi", "Đạt")


@router.delete("/{khuyen_mai_id}")
def xoa_khuyen_mai(khuyen_mai_id: int) -> JSONResponse:  # noqa: ARG001
    """Xóa hoặc tắt đợt khuyến mãi."""
    return chua_trien_khai("Xóa khuyến mãi", "Đạt")
