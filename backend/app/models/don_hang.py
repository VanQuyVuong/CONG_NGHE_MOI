"""Models nhóm Đơn hàng & Thanh toán: don_hang, chi_tiet_don_hang, thanh_toan.

Ánh xạ chính xác theo database/shop_cau_long.sql.
"""

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DECIMAL, DateTime, Enum, ForeignKey, String, TIMESTAMP, func
from sqlalchemy.dialects.mysql import BIGINT, INTEGER
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.models.nguoi_dung import NguoiDung
    from app.models.san_pham import BienTheSanPham


class DonHang(Base):
    """Bảng don_hang - thông tin đơn hàng và trạng thái giao hàng."""

    __tablename__ = "don_hang"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    ma_don_hang: Mapped[str] = mapped_column(String(30), nullable=False, unique=True)
    nguoi_dung_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True), ForeignKey("nguoi_dung.id"), nullable=False
    )
    ten_nguoi_nhan: Mapped[str] = mapped_column(String(100), nullable=False)
    sdt_nguoi_nhan: Mapped[str] = mapped_column(String(20), nullable=False)
    dia_chi_giao_hang: Mapped[str] = mapped_column(String(500), nullable=False)
    tong_tien: Mapped[Decimal] = mapped_column(DECIMAL(12, 0), nullable=False)
    ghi_chu: Mapped[str | None] = mapped_column(String(500), nullable=True)
    trang_thai: Mapped[str] = mapped_column(
        Enum(
            "cho_xu_ly",
            "da_xac_nhan",
            "dang_giao",
            "hoan_thanh",
            "da_huy",
            name="trang_thai_don_hang_enum",
        ),
        nullable=False,
        default="cho_xu_ly",
    )
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    nguoi_dung: Mapped["NguoiDung"] = relationship(back_populates="don_hang")
    chi_tiet: Mapped[list["ChiTietDonHang"]] = relationship(
        back_populates="don_hang", cascade="all, delete-orphan"
    )
    thanh_toan: Mapped[list["ThanhToan"]] = relationship(back_populates="don_hang")


class ChiTietDonHang(Base):
    """Bảng chi_tiet_don_hang - từng dòng sản phẩm tại thời điểm đặt hàng."""

    __tablename__ = "chi_tiet_don_hang"
    __table_args__ = (CheckConstraint("so_luong > 0", name="ck_chi_tiet_don_hang_so_luong"),)

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    don_hang_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("don_hang.id", ondelete="CASCADE"),
        nullable=False,
    )
    bien_the_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True), ForeignKey("bien_the_san_pham.id"), nullable=False
    )
    ten_san_pham: Mapped[str] = mapped_column(String(200), nullable=False)
    ten_bien_the: Mapped[str] = mapped_column(String(100), nullable=False)
    don_gia: Mapped[Decimal] = mapped_column(DECIMAL(12, 0), nullable=False)
    so_luong: Mapped[int] = mapped_column(INTEGER(unsigned=True), nullable=False)

    don_hang: Mapped["DonHang"] = relationship(back_populates="chi_tiet")
    bien_the: Mapped["BienTheSanPham"] = relationship(back_populates="chi_tiet_don_hang")


class ThanhToan(Base):
    """Bảng thanh_toan - lịch sử giao dịch Stripe / COD của đơn hàng."""

    __tablename__ = "thanh_toan"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    don_hang_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True), ForeignKey("don_hang.id"), nullable=False
    )
    phuong_thuc: Mapped[str] = mapped_column(
        Enum("stripe", "cod", name="phuong_thuc_thanh_toan_enum"),
        nullable=False,
        default="stripe",
    )
    stripe_session_id: Mapped[str | None] = mapped_column(String(255), unique=True, nullable=True)
    stripe_payment_intent_id: Mapped[str | None] = mapped_column(
        String(255), unique=True, nullable=True
    )
    so_tien: Mapped[Decimal] = mapped_column(DECIMAL(12, 0), nullable=False)
    trang_thai: Mapped[str] = mapped_column(
        Enum(
            "cho_xu_ly",
            "da_thanh_toan",
            "that_bai",
            "da_hoan_tien",
            name="trang_thai_thanh_toan_enum",
        ),
        nullable=False,
        default="cho_xu_ly",
    )
    ngay_thanh_toan: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, nullable=False, server_default=func.current_timestamp()
    )

    don_hang: Mapped["DonHang"] = relationship(back_populates="thanh_toan")
