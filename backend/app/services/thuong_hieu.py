"""Service xử lý nghiệp vụ Thương hiệu.

Người phụ trách: Đạt
"""

from sqlalchemy.orm import Session


class ThuongHieuService:
    """Nghiệp vụ đọc và quản trị thương hiệu."""

    def __init__(self, db: Session) -> None:
        self.db = db
