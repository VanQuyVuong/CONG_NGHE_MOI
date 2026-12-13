"""Repository truy vấn CSDL cho nhóm Thương hiệu (thuong_hieu).

Người phụ trách: Đạt
"""

from sqlalchemy.orm import Session


class ThuongHieuRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến thương hiệu."""

    def __init__(self, db: Session) -> None:
        self.db = db
