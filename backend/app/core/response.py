"""Chuẩn hóa định dạng phản hồi API và bộ xử lý ngoại lệ toàn cục.

Mọi API đều trả về cấu trúc thống nhất:
{
    "success": true | false,
    "message": "...",
    "data": ...
}
"""

from typing import Any

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException


def tra_ve_thanh_cong(
    data: Any = None,
    message: str = "Thành công",
    status_code: int = status.HTTP_200_OK,
) -> JSONResponse:
    """Trả về JSON thành công theo chuẩn dự án."""
    return JSONResponse(
        status_code=status_code,
        content={
            "success": True,
            "message": message,
            "data": data,
        },
    )


def tra_ve_loi(
    message: str = "Đã xảy ra lỗi",
    status_code: int = status.HTTP_400_BAD_REQUEST,
    data: Any = None,
) -> JSONResponse:
    """Trả về JSON lỗi theo chuẩn dự án."""
    return JSONResponse(
        status_code=status_code,
        content={
            "success": False,
            "message": message,
            "data": data,
        },
    )


def chua_trien_khai(ten_chuc_nang: str, nguoi_phu_trach: str) -> JSONResponse:
    """Trả về mã 501 cho các endpoint khung chưa triển khai nghiệp vụ."""
    return tra_ve_loi(
        message=f"Chức năng '{ten_chuc_nang}' chưa được triển khai (Phụ trách: {nguoi_phu_trach}).",
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        data=None,
    )


def dang_ky_xu_ly_loi(app: FastAPI) -> None:
    """Đăng ký exception handler để mọi lỗi HTTP/422/500 đều có cùng cấu trúc JSON."""

    @app.exception_handler(HTTPException)
    @app.exception_handler(StarletteHTTPException)
    async def xu_ly_http_exception(
        request: Request,  # noqa: ARG001
        exc: StarletteHTTPException,
    ) -> JSONResponse:
        thong_bao_mac_dinh = {
            401: "Chưa xác thực hoặc phiên đăng nhập không hợp lệ.",
            403: "Bạn không có quyền truy cập tài nguyên này.",
            404: "Không tìm thấy tài nguyên yêu cầu.",
            405: "Phương thức HTTP không được hỗ trợ.",
        }
        message = (
            exc.detail
            if isinstance(exc.detail, str) and exc.detail
            else thong_bao_mac_dinh.get(exc.status_code, "Yêu cầu không hợp lệ.")
        )
        return tra_ve_loi(
            message=message,
            status_code=exc.status_code,
            data=None if isinstance(exc.detail, str) else exc.detail,
        )

    @app.exception_handler(RequestValidationError)
    async def xu_ly_validation_error(
        request: Request,  # noqa: ARG001
        exc: RequestValidationError,
    ) -> JSONResponse:
        return tra_ve_loi(
            message="Dữ liệu đầu vào không hợp lệ.",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            data=exc.errors(),
        )

    @app.exception_handler(Exception)
    async def xu_ly_loi_he_thong(
        request: Request,  # noqa: ARG001
        exc: Exception,  # noqa: ARG001
    ) -> JSONResponse:
        return tra_ve_loi(
            message="Lỗi hệ thống nội bộ.",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            data=None,
        )
