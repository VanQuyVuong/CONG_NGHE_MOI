"""Repository truy vấn CSDL cho nhóm Thống kê quản trị.

Người phụ trách: Vỹ
"""

from sqlalchemy.orm import Session


class ThongKeRepository:
    """Chứa các hàm truy vấn tổng hợp doanh thu, đơn hàng, sản phẩm bán chạy."""

    def __init__(self, db: Session) -> None:
        self.db = db
