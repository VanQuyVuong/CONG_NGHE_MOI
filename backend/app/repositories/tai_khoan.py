"""Repository truy vấn CSDL cho nhóm Tài khoản (nguoi_dung, tai_khoan_lien_ket).

Người phụ trách: Vương
"""

from sqlalchemy.orm import Session


class TaiKhoanRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến tài khoản người dùng."""

    def __init__(self, db: Session) -> None:
        self.db = db
