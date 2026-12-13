"""Repository truy vấn CSDL cho nhóm Thanh toán (thanh_toan).

Người phụ trách: Vỹ
"""

from sqlalchemy.orm import Session


class ThanhToanRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến giao dịch thanh toán."""

    def __init__(self, db: Session) -> None:
        self.db = db
