"""Repository truy vấn CSDL cho nhóm Khuyến mãi (khuyen_mai, khuyen_mai_san_pham).

Người phụ trách: Đạt
"""

from sqlalchemy.orm import Session


class KhuyenMaiRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến đợt khuyến mãi."""

    def __init__(self, db: Session) -> None:
        self.db = db
