"""Model nhóm Giỏ hàng: gio_hang.

Ánh xạ chính xác theo database/shop_cau_long.sql.
"""

from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.mysql import BIGINT, INTEGER
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.models.nguoi_dung import NguoiDung
    from app.models.san_pham import BienTheSanPham


class GioHang(Base):
    """Bảng gio_hang - các biến thể sản phẩm trong giỏ của từng người dùng."""

    __tablename__ = "gio_hang"
    __table_args__ = (
        CheckConstraint("so_luong > 0", name="ck_gio_hang_so_luong"),
        UniqueConstraint("nguoi_dung_id", "bien_the_id"),
    )

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    nguoi_dung_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("nguoi_dung.id", ondelete="CASCADE"),
        nullable=False,
    )
    bien_the_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("bien_the_san_pham.id", ondelete="CASCADE"),
        nullable=False,
    )
    so_luong: Mapped[int] = mapped_column(INTEGER(unsigned=True), nullable=False, default=1)

    nguoi_dung: Mapped["NguoiDung"] = relationship(back_populates="gio_hang")
    bien_the: Mapped["BienTheSanPham"] = relationship(back_populates="gio_hang")
