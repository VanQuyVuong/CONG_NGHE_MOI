"""Models nhóm Khuyến mãi: khuyen_mai, khuyen_mai_san_pham.

Ánh xạ chính xác theo database/shop_cau_long.sql.
"""

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, CheckConstraint, DECIMAL, DateTime, Enum, ForeignKey, String
from sqlalchemy.dialects.mysql import BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.models.san_pham import BienTheSanPham


class KhuyenMai(Base):
    """Bảng khuyen_mai - đợt giảm giá theo phần trăm hoặc số tiền."""

    __tablename__ = "khuyen_mai"
    __table_args__ = (
        CheckConstraint("ngay_ket_thuc > ngay_bat_dau", name="ck_khuyen_mai_thoi_gian"),
        CheckConstraint(
            "gia_tri_giam > 0 AND (kieu_giam = 'so_tien' OR gia_tri_giam <= 100)",
            name="ck_khuyen_mai_gia_tri",
        ),
    )

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    ten: Mapped[str] = mapped_column(String(150), nullable=False)
    kieu_giam: Mapped[str] = mapped_column(
        Enum("phan_tram", "so_tien", name="kieu_giam_enum"),
        nullable=False,
    )
    gia_tri_giam: Mapped[Decimal] = mapped_column(DECIMAL(12, 0), nullable=False)
    ngay_bat_dau: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    ngay_ket_thuc: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    dang_hoat_dong: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    san_pham_ap_dung: Mapped[list["KhuyenMaiSanPham"]] = relationship(
        back_populates="khuyen_mai", cascade="all, delete-orphan"
    )


class KhuyenMaiSanPham(Base):
    """Bảng khuyen_mai_san_pham - liên kết đợt khuyến mãi với từng biến thể sản phẩm."""

    __tablename__ = "khuyen_mai_san_pham"

    khuyen_mai_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("khuyen_mai.id", ondelete="CASCADE"),
        primary_key=True,
    )
    bien_the_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("bien_the_san_pham.id", ondelete="CASCADE"),
        primary_key=True,
    )

    khuyen_mai: Mapped["KhuyenMai"] = relationship(back_populates="san_pham_ap_dung")
    bien_the: Mapped["BienTheSanPham"] = relationship(back_populates="khuyen_mai_ap_dung")
