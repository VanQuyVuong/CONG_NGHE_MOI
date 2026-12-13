"""Schemas cho nhóm Khuyến mãi.

Người phụ trách: Đạt
"""

from pydantic import BaseModel, ConfigDict


class KhuyenMaiRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho đợt khuyến mãi."""


class KhuyenMaiResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho đợt khuyến mãi."""

    model_config = ConfigDict(from_attributes=True)
