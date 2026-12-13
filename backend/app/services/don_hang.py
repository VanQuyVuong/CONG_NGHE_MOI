"""Service xử lý nghiệp vụ Đơn hàng.

Người phụ trách: Kim
"""

from sqlalchemy.orm import Session


class DonHangService:
    """Nghiệp vụ đặt hàng, theo dõi, hủy đơn và cập nhật trạng thái giao hàng."""

    def __init__(self, db: Session) -> None:
        self.db = db
