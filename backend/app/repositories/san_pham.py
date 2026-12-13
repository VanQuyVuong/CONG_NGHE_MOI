"""Repository truy vấn CSDL cho nhóm Sản phẩm (san_pham, bien_the_san_pham, hinh_anh_san_pham, v_gia_san_pham).

Người phụ trách: Đạt
"""

from sqlalchemy.orm import Session


class SanPhamRepository:
    """Chứa các hàm truy vấn CSDL liên quan đến sản phẩm, biến thể và hình ảnh."""

    def __init__(self, db: Session) -> None:
        self.db = db
