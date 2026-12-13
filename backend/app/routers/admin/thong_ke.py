"""Router Quản trị Thống kê (doanh thu, đơn hàng, sản phẩm bán chạy).

Người phụ trách: Vỹ
"""

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse

from app.core.deps import yeu_cau_quan_tri
from app.core.response import chua_trien_khai

router = APIRouter(
    prefix="/quan-tri/thong-ke",
    tags=["Quản trị - Thống kê"],
    dependencies=[Depends(yeu_cau_quan_tri)],
)


@router.get("/tong-quan")
def thong_ke_tong_quan() -> JSONResponse:
    """Lấy các chỉ số tổng quan cho trang Dashboard quản trị."""
    return chua_trien_khai("Thống kê tổng quan", "Vỹ")


@router.get("/doanh-thu-theo-thang")
def doanh_thu_theo_thang() -> JSONResponse:
    """Thống kê doanh thu theo tháng."""
    return chua_trien_khai("Thống kê doanh thu theo tháng", "Vỹ")
