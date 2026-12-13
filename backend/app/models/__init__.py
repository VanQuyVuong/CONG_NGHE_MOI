"""Xuất toàn bộ 16 model bảng và 1 model view chỉ đọc khớp với database/shop_cau_long.sql."""

from app.models.chatbot import PhienChat, TinNhanChat
from app.models.don_hang import ChiTietDonHang, DonHang, ThanhToan
from app.models.gio_hang import GioHang
from app.models.khuyen_mai import KhuyenMai, KhuyenMaiSanPham
from app.models.nguoi_dung import DiaChi, NguoiDung, TaiKhoanLienKet
from app.models.san_pham import (
    BienTheSanPham,
    DanhMuc,
    HinhAnhSanPham,
    SanPham,
    ThuongHieu,
)
from app.models.views import VGiaSanPham

__all__ = [
    # 1. Tài khoản (3 bảng)
    "NguoiDung",
    "TaiKhoanLienKet",
    "DiaChi",
    # 2. Sản phẩm & Khuyến mãi (7 bảng)
    "DanhMuc",
    "ThuongHieu",
    "SanPham",
    "BienTheSanPham",
    "HinhAnhSanPham",
    "KhuyenMai",
    "KhuyenMaiSanPham",
    # 3. Giỏ hàng (1 bảng)
    "GioHang",
    # 4. Đơn hàng & Thanh toán (3 bảng)
    "DonHang",
    "ChiTietDonHang",
    "ThanhToan",
    # 5. Chatbot (2 bảng)
    "PhienChat",
    "TinNhanChat",
    # 6. View chỉ đọc (1 view)
    "VGiaSanPham",
]
