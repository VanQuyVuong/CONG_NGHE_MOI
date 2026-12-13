"""Schemas cho nhóm Sản phẩm & Biến thể.

Người phụ trách: Đạt
"""

from pydantic import BaseModel, ConfigDict


class SanPhamRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho sản phẩm và biến thể."""


class SanPhamResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho sản phẩm và biến thể."""

    model_config = ConfigDict(from_attributes=True)
