"""Điểm khởi chạy chính của ứng dụng Backend FastAPI (Shop Cầu Lông)."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.response import dang_ky_xu_ly_loi
from app.routers import (
    auth,
    chatbot,
    danh_muc,
    dia_chi,
    don_hang,
    gio_hang,
    health,
    ho_so,
    san_pham,
    stripe_webhook,
    thanh_toan,
    thuong_hieu,
)
from app.routers.admin import (
    danh_muc as admin_danh_muc,
    don_hang as admin_don_hang,
    khach_hang as admin_khach_hang,
    khuyen_mai as admin_khuyen_mai,
    san_pham as admin_san_pham,
    thong_ke as admin_thong_ke,
    thuong_hieu as admin_thuong_hieu,
)

API_PREFIX = "/api/v1"


def tao_ung_dung() -> FastAPI:
    """Khởi tạo và cấu hình ứng dụng FastAPI."""
    ung_dung = FastAPI(
        title=settings.APP_NAME,
        version="0.1.0",
        description="Hệ thống API thương mại điện tử Shop Cầu Lông (FastAPI + MySQL).",
    )

    # Cấu hình CORS cho Frontend React (Vite)
    ung_dung.add_middleware(
        CORSMiddleware,
        allow_origins=[
            settings.FRONTEND_URL,
            "http://127.0.0.1:5173",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Chuẩn hóa định dạng phản hồi lỗi toàn cục
    dang_ky_xu_ly_loi(ung_dung)

    # Gắn các router công khai & khách hàng với tiền tố /api/v1
    ung_dung.include_router(health.router, prefix=API_PREFIX)
    ung_dung.include_router(auth.router, prefix=API_PREFIX)
    ung_dung.include_router(ho_so.router, prefix=API_PREFIX)
    ung_dung.include_router(san_pham.router, prefix=API_PREFIX)
    ung_dung.include_router(danh_muc.router, prefix=API_PREFIX)
    ung_dung.include_router(thuong_hieu.router, prefix=API_PREFIX)
    ung_dung.include_router(gio_hang.router, prefix=API_PREFIX)
    ung_dung.include_router(dia_chi.router, prefix=API_PREFIX)
    ung_dung.include_router(don_hang.router, prefix=API_PREFIX)
    ung_dung.include_router(thanh_toan.router, prefix=API_PREFIX)
    ung_dung.include_router(stripe_webhook.router, prefix=API_PREFIX)
    ung_dung.include_router(chatbot.router, prefix=API_PREFIX)

    # Gắn các router quản trị (mỗi router đã gắn dependency yeu_cau_quan_tri)
    ung_dung.include_router(admin_khach_hang.router, prefix=API_PREFIX)
    ung_dung.include_router(admin_san_pham.router, prefix=API_PREFIX)
    ung_dung.include_router(admin_danh_muc.router, prefix=API_PREFIX)
    ung_dung.include_router(admin_thuong_hieu.router, prefix=API_PREFIX)
    ung_dung.include_router(admin_khuyen_mai.router, prefix=API_PREFIX)
    ung_dung.include_router(admin_don_hang.router, prefix=API_PREFIX)
    ung_dung.include_router(admin_thong_ke.router, prefix=API_PREFIX)

    return ung_dung


app = tao_ung_dung()
