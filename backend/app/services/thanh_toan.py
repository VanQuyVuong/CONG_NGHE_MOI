"""Service xử lý nghiệp vụ Thanh toán (Stripe & COD).

Người phụ trách: Vỹ
"""

from sqlalchemy.orm import Session


class ThanhToanService:
    """Nghiệp vụ điều phối thanh toán cho đơn hàng."""

    def __init__(self, db: Session) -> None:
        self.db = db
