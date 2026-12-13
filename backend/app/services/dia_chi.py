"""Service xử lý nghiệp vụ Địa chỉ giao hàng.

Người phụ trách: Kim
"""

from sqlalchemy.orm import Session


class DiaChiService:
    """Nghiệp vụ quản lý sổ địa chỉ nhận hàng của khách."""

    def __init__(self, db: Session) -> None:
        self.db = db
