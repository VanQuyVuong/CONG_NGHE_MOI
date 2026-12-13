"""Router Xác thực: đăng ký, đăng nhập, quên mật khẩu, OAuth Google/Facebook.

Người phụ trách: Vương
"""

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.core.response import chua_trien_khai

router = APIRouter(prefix="/xac-thuc", tags=["Xác thực"])


@router.post("/dang-ky")
def dang_ky() -> JSONResponse:
    """Đăng ký tài khoản khách hàng mới."""
    return chua_trien_khai("Đăng ký tài khoản", "Vương")


@router.post("/dang-nhap")
def dang_nhap() -> JSONResponse:
    """Đăng nhập bằng tên đăng nhập/email và mật khẩu."""
    return chua_trien_khai("Đăng nhập", "Vương")


@router.post("/quen-mat-khau")
def quen_mat_khau() -> JSONResponse:
    """Gửi email đặt lại mật khẩu qua Mailtrap."""
    return chua_trien_khai("Quên mật khẩu", "Vương")


@router.post("/dat-lai-mat-khau")
def dat_lai_mat_khau() -> JSONResponse:
    """Đặt lại mật khẩu mới từ token."""
    return chua_trien_khai("Đặt lại mật khẩu", "Vương")


@router.get("/google")
def dang_nhap_google() -> JSONResponse:
    """Chuyển hướng đăng nhập bằng Google OAuth2."""
    return chua_trien_khai("Đăng nhập Google", "Vương")


@router.get("/google/callback")
def google_callback() -> JSONResponse:
    """Nhận phản hồi callback từ Google OAuth2."""
    return chua_trien_khai("Callback Google OAuth2", "Vương")


@router.get("/facebook")
def dang_nhap_facebook() -> JSONResponse:
    """Chuyển hướng đăng nhập bằng Facebook OAuth2."""
    return chua_trien_khai("Đăng nhập Facebook", "Vương")


@router.get("/facebook/callback")
def facebook_callback() -> JSONResponse:
    """Nhận phản hồi callback từ Facebook OAuth2."""
    return chua_trien_khai("Callback Facebook OAuth2", "Vương")
