"""Repository truy vấn CSDL cho nhóm Địa chỉ giao hàng (dia_chi).

Người phụ trách: Kim
"""

from sqlalchemy.orm import Session


class DiaChiRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến địa chỉ nhận hàng."""

    def __init__(self, db: Session) -> None:
        self.db = db
