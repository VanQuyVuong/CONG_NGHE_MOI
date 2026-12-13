"""Tiện ích băm mật khẩu (bcrypt) và tạo/giải mã JWT (PyJWT)."""

from datetime import datetime, timedelta, timezone
from typing import Any

import bcrypt
import jwt

from app.core.config import settings


def bam_mat_khau(mat_khau_tho: str) -> str:
    """Băm mật khẩu bằng bcrypt."""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(mat_khau_tho.encode("utf-8"), salt).decode("utf-8")


def kiem_tra_mat_khau(mat_khau_tho: str, mat_khau_da_bam: str) -> bool:
    """Kiểm tra mật khẩu thô có khớp với chuỗi bcrypt đã lưu hay không."""
    return bcrypt.checkpw(
        mat_khau_tho.encode("utf-8"),
        mat_khau_da_bam.encode("utf-8"),
    )


def tao_access_token(
    du_lieu: dict[str, Any],
    thoi_han_phut: int | None = None,
) -> str:
    """Tạo JWT access token có thời hạn."""
    payload = du_lieu.copy()
    het_han = datetime.now(timezone.utc) + timedelta(
        minutes=thoi_han_phut or settings.JWT_EXPIRE_MINUTES
    )
    payload["exp"] = het_han
    return jwt.encode(
        payload,
        settings.JWT_SECRET,
        algorithm=settings.JWT_ALGORITHM,
    )


def giai_ma_access_token(token: str) -> dict[str, Any]:
    """Giải mã và xác thực JWT access token."""
    return jwt.decode(
        token,
        settings.JWT_SECRET,
        algorithms=[settings.JWT_ALGORITHM],
    )
