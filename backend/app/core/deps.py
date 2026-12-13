"""Các dependency dùng chung: phiên CSDL, lấy người dùng hiện tại, kiểm tra quyền quản trị."""

from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import giai_ma_access_token
from app.models.nguoi_dung import NguoiDung

bearer_scheme = HTTPBearer(auto_error=False)


def lay_nguoi_dung_hien_tai(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)],
    db: Annotated[Session, Depends(get_db)],
) -> NguoiDung:
    """Khung dependency xác thực JWT và trả về bản ghi NguoiDung hiện tại.

    Trả về 401 nếu thiếu token, token hết hạn/không hợp lệ hoặc tài khoản bị khóa.
    """
    if credentials is None or not credentials.credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Vui lòng đăng nhập để tiếp tục.",
        )

    try:
        payload = giai_ma_access_token(credentials.credentials)
        nguoi_dung_id = payload.get("sub")
        if nguoi_dung_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token không hợp lệ.",
            )
    except jwt.PyJWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Phiên đăng nhập không hợp lệ hoặc đã hết hạn.",
        ) from exc

    nguoi_dung = db.get(NguoiDung, int(nguoi_dung_id))
    if nguoi_dung is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tài khoản không tồn tại.",
        )

    if not nguoi_dung.dang_hoat_dong:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Tài khoản đã bị khóa.",
        )

    return nguoi_dung


def yeu_cau_quan_tri(
    nguoi_dung: Annotated[NguoiDung, Depends(lay_nguoi_dung_hien_tai)],
) -> NguoiDung:
    """Dependency kiểm tra quyền quản trị (vai_tro == 'quan_tri').

    Mọi router trong thư mục routers/admin/ bắt buộc gắn dependency này.
    """
    if nguoi_dung.vai_tro != "quan_tri":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chỉ quản trị viên mới có quyền thực hiện thao tác này.",
        )
    return nguoi_dung
