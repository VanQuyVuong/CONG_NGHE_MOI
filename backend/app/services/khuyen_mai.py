"""Service xử lý nghiệp vụ Khuyến mãi.

Người phụ trách: Đạt
"""

from sqlalchemy.orm import Session


class KhuyenMaiService:
    """Nghiệp vụ tạo, cập nhật và gán biến thể vào đợt khuyến mãi."""

    def __init__(self, db: Session) -> None:
        self.db = db
