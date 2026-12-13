"""Model ánh xạ VIEW chỉ đọc trong MySQL: v_gia_san_pham.

LƯU Ý QUAN TRỌNG:
- v_gia_san_pham là VIEW (bảng ảo) được định nghĩa trong database/shop_cau_long.sql.
- CHỈ DÙNG ĐỂ ĐỌC (SELECT). Không thực hiện INSERT, UPDATE, DELETE trên model này.
"""

from decimal import Decimal

from sqlalchemy import Boolean, DECIMAL, String
from sqlalchemy.dialects.mysql import BIGINT, INTEGER
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class VGiaSanPham(Base):
    """VIEW v_gia_san_pham (chỉ đọc) - tự tính giá bán sau khuyến mãi cho từng biến thể."""

    __tablename__ = "v_gia_san_pham"
    __table_args__ = {"info": {"is_view": True, "read_only": True}}

    bien_the_id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True)
    san_pham_id: Mapped[int] = mapped_column(BIGINT(unsigned=True), nullable=False)
    ten_san_pham: Mapped[str] = mapped_column(String(200), nullable=False)
    ten_bien_the: Mapped[str] = mapped_column(String(100), nullable=False)
    danh_muc_id: Mapped[int] = mapped_column(BIGINT(unsigned=True), nullable=False)
    thuong_hieu_id: Mapped[int | None] = mapped_column(BIGINT(unsigned=True), nullable=True)
    gia: Mapped[Decimal] = mapped_column(DECIMAL(12, 0), nullable=False)
    ton_kho: Mapped[int] = mapped_column(INTEGER(unsigned=True), nullable=False)
    gia_ban: Mapped[Decimal] = mapped_column(DECIMAL(12, 0), nullable=False)
    dang_giam_gia: Mapped[bool] = mapped_column(Boolean, nullable=False)
