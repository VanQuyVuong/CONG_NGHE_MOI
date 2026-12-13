"""Router kiểm tra trạng thái sống của server và kết nối cơ sở dữ liệu."""

from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.database import kiem_tra_ket_noi_db
from app.core.response import tra_ve_loi, tra_ve_thanh_cong

router = APIRouter(tags=["Hệ thống"])


@router.get("/health")
def kiem_tra_suc_khoe() -> JSONResponse:
    """Kiểm tra ứng dụng Backend đang hoạt động."""
    return tra_ve_thanh_cong(
        data={
            "app": settings.APP_NAME,
            "env": settings.APP_ENV,
            "status": "ok",
        },
        message="Hệ thống đang hoạt động bình thường.",
    )


@router.get("/health/db")
def kiem_tra_suc_khoe_db() -> JSONResponse:
    """Thử kết nối tới cơ sở dữ liệu MySQL."""
    thanh_cong, thong_bao = kiem_tra_ket_noi_db()
    if thanh_cong:
        return tra_ve_thanh_cong(
            data={"database": "connected"},
            message=thong_bao,
        )
    return tra_ve_loi(
        message=thong_bao,
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        data={"database": "disconnected"},
    )
