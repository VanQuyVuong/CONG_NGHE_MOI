"""Repository truy vấn CSDL cho nhóm Giỏ hàng (gio_hang).

Người phụ trách: Kim
"""

from sqlalchemy.orm import Session


class GioHangRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến giỏ hàng."""

    def __init__(self, db: Session) -> None:
        self.db = db
