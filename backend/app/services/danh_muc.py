"""Service xử lý nghiệp vụ Danh mục sản phẩm.

Người phụ trách: Đạt
"""

from sqlalchemy.orm import Session


class DanhMucService:
    """Nghiệp vụ đọc và quản trị danh mục."""

    def __init__(self, db: Session) -> None:
        self.db = db
