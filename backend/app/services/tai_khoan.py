"""Service xử lý nghiệp vụ Tài khoản, Đăng nhập, OAuth2 và Hồ sơ.

Người phụ trách: Vương
"""

from sqlalchemy.orm import Session


class TaiKhoanService:
    """Nghiệp vụ đăng ký, đăng nhập, quên mật khẩu, OAuth và quản lý khách hàng."""

    def __init__(self, db: Session) -> None:
        self.db = db
