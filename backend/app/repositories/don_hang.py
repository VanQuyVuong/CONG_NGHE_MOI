"""Repository truy vấn CSDL cho nhóm Đơn hàng (don_hang, chi_tiet_don_hang).

Người phụ trách: Kim
"""

from sqlalchemy.orm import Session


class DonHangRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến đơn hàng và chi tiết đơn hàng."""

    def __init__(self, db: Session) -> None:
        self.db = db
