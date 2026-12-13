"""Models nhóm Sản phẩm: danh_muc, thuong_hieu, san_pham, bien_the_san_pham, hinh_anh_san_pham.

Ánh xạ chính xác theo database/shop_cau_long.sql.
"""

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, DECIMAL, Enum, ForeignKey, Index, String, TIMESTAMP, Text, func
from sqlalchemy.dialects.mysql import BIGINT, INTEGER
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.models.don_hang import ChiTietDonHang
    from app.models.gio_hang import GioHang
    from app.models.khuyen_mai import KhuyenMaiSanPham


class DanhMuc(Base):
    """Bảng danh_muc - danh mục sản phẩm cầu lông."""

    __tablename__ = "danh_muc"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    ten: Mapped[str] = mapped_column(String(100), nullable=False)
    slug: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)

    san_pham: Mapped[list["SanPham"]] = relationship(back_populates="danh_muc")


class ThuongHieu(Base):
    """Bảng thuong_hieu - hãng sản xuất (Yonex, Lining, Victor...)."""

    __tablename__ = "thuong_hieu"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    ten: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    san_pham: Mapped[list["SanPham"]] = relationship(back_populates="thuong_hieu")


class SanPham(Base):
    """Bảng san_pham - thông tin chung của sản phẩm."""

    __tablename__ = "san_pham"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    danh_muc_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True), ForeignKey("danh_muc.id"), nullable=False
    )
    thuong_hieu_id: Mapped[int | None] = mapped_column(
        BIGINT(unsigned=True), ForeignKey("thuong_hieu.id"), nullable=True
    )
    ten: Mapped[str] = mapped_column(String(200), nullable=False)
    slug: Mapped[str] = mapped_column(String(220), nullable=False, unique=True)
    mo_ta: Mapped[str | None] = mapped_column(Text, nullable=True)
    trinh_do: Mapped[str | None] = mapped_column(
        Enum("moi_choi", "trung_binh", "nang_cao", name="trinh_do_san_pham_enum"),
        nullable=True,
    )
    dang_hoat_dong: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        TIMESTAMP,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    danh_muc: Mapped["DanhMuc"] = relationship(back_populates="san_pham")
    thuong_hieu: Mapped["ThuongHieu | None"] = relationship(back_populates="san_pham")
    bien_the: Mapped[list["BienTheSanPham"]] = relationship(back_populates="san_pham")
    hinh_anh: Mapped[list["HinhAnhSanPham"]] = relationship(
        back_populates="san_pham", cascade="all, delete-orphan"
    )


class BienTheSanPham(Base):
    """Bảng bien_the_san_pham - biến thể cụ thể (vợt 4U-G5, giày size 42...)."""

    __tablename__ = "bien_the_san_pham"
    __table_args__ = (Index("idx_bien_the_gia", "gia"),)

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    san_pham_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True), ForeignKey("san_pham.id"), nullable=False
    )
    ma_sku: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    ten_bien_the: Mapped[str] = mapped_column(String(100), nullable=False)
    gia: Mapped[Decimal] = mapped_column(DECIMAL(12, 0), nullable=False)
    ton_kho: Mapped[int] = mapped_column(INTEGER(unsigned=True), nullable=False, default=0)
    dang_hoat_dong: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    san_pham: Mapped["SanPham"] = relationship(back_populates="bien_the")
    khuyen_mai_ap_dung: Mapped[list["KhuyenMaiSanPham"]] = relationship(
        back_populates="bien_the", cascade="all, delete-orphan"
    )
    gio_hang: Mapped[list["GioHang"]] = relationship(
        back_populates="bien_the", cascade="all, delete-orphan"
    )
    chi_tiet_don_hang: Mapped[list["ChiTietDonHang"]] = relationship(back_populates="bien_the")


class HinhAnhSanPham(Base):
    """Bảng hinh_anh_san_pham - danh sách hình ảnh của sản phẩm."""

    __tablename__ = "hinh_anh_san_pham"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    san_pham_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("san_pham.id", ondelete="CASCADE"),
        nullable=False,
    )
    duong_dan: Mapped[str] = mapped_column(String(500), nullable=False)
    anh_chinh: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)

    san_pham: Mapped["SanPham"] = relationship(back_populates="hinh_anh")
