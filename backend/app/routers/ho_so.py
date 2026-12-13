"""Router Hồ sơ cá nhân người dùng.

Người phụ trách: Vương
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import lay_nguoi_dung_hien_tai
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/ho-so",
    tags=["Hồ sơ"],
    dependencies=[Depends(lay_nguoi_dung_hien_tai)],
)


@router.get("")
def xem_ho_so() -> JSONResponse:
    """Lấy thông tin hồ sơ người dùng đang đăng nhập."""
    return chua_trien_khai("Xem hồ sơ cá nhân", "Vương")


@router.put("")
def cap_nhat_ho_so() -> JSONResponse:
    """Cập nhật thông tin cá nhân."""
    return chua_trien_khai("Cập nhật hồ sơ cá nhân", "Vương")


@router.put("/doi-mat-khau")
def doi_mat_khau() -> JSONResponse:
    """Đổi mật khẩu tài khoản hiện tại."""
    return chua_trien_khai("Đổi mật khẩu", "Vương")
