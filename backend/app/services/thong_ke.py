"""Service xử lý nghiệp vụ Thống kê quản trị.

Người phụ trách: Vỹ
"""

from sqlalchemy.orm import Session


class ThongKeService:
    """Nghiệp vụ tổng hợp số liệu dashboard cho quản trị viên."""

    def __init__(self, db: Session) -> None:
        self.db = db
