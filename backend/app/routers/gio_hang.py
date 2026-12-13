"""Router Giỏ hàng phía khách hàng.

Người phụ trách: Kim
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import lay_nguoi_dung_hien_tai
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/gio-hang",
    tags=["Giỏ hàng"],
    dependencies=[Depends(lay_nguoi_dung_hien_tai)],
)


@router.get("")
def xem_gio_hang() -> JSONResponse:
    """Xem danh sách sản phẩm trong giỏ hàng hiện tại."""
    return chua_trien_khai("Xem giỏ hàng", "Kim")


@router.post("/them")
def them_vao_gio() -> JSONResponse:
    """Thêm biến thể sản phẩm vào giỏ hàng."""
    return chua_trien_khai("Thêm vào giỏ hàng", "Kim")


@router.put("/{gio_hang_id}")
def cap_nhat_so_luong(gio_hang_id: int) -> JSONResponse:  # noqa: ARG001
    """Cập nhật số lượng sản phẩm trong giỏ hàng."""
    return chua_trien_khai("Cập nhật số lượng giỏ hàng", "Kim")


@router.delete("/{gio_hang_id}")
def xoa_khoi_gio(gio_hang_id: int) -> JSONResponse:  # noqa: ARG001
    """Xóa một mục khỏi giỏ hàng."""
    return chua_trien_khai("Xóa sản phẩm khỏi giỏ hàng", "Kim")
