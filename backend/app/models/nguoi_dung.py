"""Models nhóm Tài khoản: nguoi_dung, tai_khoan_lien_ket, dia_chi.

Ánh xạ chính xác theo database/shop_cau_long.sql.
"""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, String, TIMESTAMP, UniqueConstraint, func
from sqlalchemy.dialects.mysql import BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.models.chatbot import PhienChat
    from app.models.don_hang import DonHang
    from app.models.gio_hang import GioHang


class NguoiDung(Base):
    """Bảng nguoi_dung - tài khoản khách hàng và quản trị viên."""

    __tablename__ = "nguoi_dung"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    ten: Mapped[str] = mapped_column(String(100), nullable=False)
    ten_dang_nhap: Mapped[str | None] = mapped_column(String(50), unique=True, nullable=True)
    email: Mapped[str | None] = mapped_column(String(150), unique=True, nullable=True)
    mat_khau: Mapped[str | None] = mapped_column(String(255), nullable=True)
    so_dien_thoai: Mapped[str | None] = mapped_column(String(20), nullable=True)
    vai_tro: Mapped[str] = mapped_column(
        Enum("khach_hang", "quan_tri", name="vai_tro_enum"),
        nullable=False,
        default="khach_hang",
    )
    dang_hoat_dong: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    ngay_xac_thuc_email: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    tai_khoan_lien_ket: Mapped[list["TaiKhoanLienKet"]] = relationship(
        back_populates="nguoi_dung", cascade="all, delete-orphan"
    )
    dia_chi: Mapped[list["DiaChi"]] = relationship(
        back_populates="nguoi_dung", cascade="all, delete-orphan"
    )
    gio_hang: Mapped[list["GioHang"]] = relationship(
        back_populates="nguoi_dung", cascade="all, delete-orphan"
    )
    don_hang: Mapped[list["DonHang"]] = relationship(back_populates="nguoi_dung")
    phien_chat: Mapped[list["PhienChat"]] = relationship(
        back_populates="nguoi_dung", cascade="all, delete-orphan"
    )


class TaiKhoanLienKet(Base):
    """Bảng tai_khoan_lien_ket - liên kết đăng nhập Google/Facebook."""

    __tablename__ = "tai_khoan_lien_ket"
    __table_args__ = (UniqueConstraint("nha_cung_cap", "ma_tai_khoan_lien_ket"),)

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    nguoi_dung_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("nguoi_dung.id", ondelete="CASCADE"),
        nullable=False,
    )
    nha_cung_cap: Mapped[str] = mapped_column(
        Enum("google", "facebook", name="nha_cung_cap_enum"),
        nullable=False,
    )
    ma_tai_khoan_lien_ket: Mapped[str] = mapped_column(String(191), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, nullable=False, server_default=func.current_timestamp()
    )

    nguoi_dung: Mapped["NguoiDung"] = relationship(back_populates="tai_khoan_lien_ket")


class DiaChi(Base):
    """Bảng dia_chi - địa chỉ giao hàng của khách hàng."""

    __tablename__ = "dia_chi"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    nguoi_dung_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("nguoi_dung.id", ondelete="CASCADE"),
        nullable=False,
    )
    ten_nguoi_nhan: Mapped[str] = mapped_column(String(100), nullable=False)
    so_dien_thoai: Mapped[str] = mapped_column(String(20), nullable=False)
    dia_chi_cu_the: Mapped[str] = mapped_column(String(255), nullable=False)
    phuong_xa: Mapped[str | None] = mapped_column(String(100), nullable=True)
    tinh_thanh: Mapped[str] = mapped_column(String(100), nullable=False)
    mac_dinh: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    nguoi_dung: Mapped["NguoiDung"] = relationship(back_populates="dia_chi")
