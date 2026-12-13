"""Service xử lý nghiệp vụ Giỏ hàng.

Người phụ trách: Kim
"""

from sqlalchemy.orm import Session


class GioHangService:
    """Nghiệp vụ thêm, sửa số lượng, xóa sản phẩm trong giỏ hàng."""

    def __init__(self, db: Session) -> None:
        self.db = db
