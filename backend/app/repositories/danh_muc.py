"""Repository truy vấn CSDL cho nhóm Danh mục (danh_muc).

Người phụ trách: Đạt
"""

from sqlalchemy.orm import Session


class DanhMucRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến danh mục sản phẩm."""

    def __init__(self, db: Session) -> None:
        self.db = db
