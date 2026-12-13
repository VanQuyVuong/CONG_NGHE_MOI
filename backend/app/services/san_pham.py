"""Service xử lý nghiệp vụ Sản phẩm, Biến thể và Hình ảnh.

Người phụ trách: Đạt
"""

from sqlalchemy.orm import Session


class SanPhamService:
    """Nghiệp vụ tìm kiếm, lọc và quản trị sản phẩm."""

    def __init__(self, db: Session) -> None:
        self.db = db
