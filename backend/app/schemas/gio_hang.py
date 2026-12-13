"""Schemas cho nhóm Giỏ hàng.

Người phụ trách: Kim
"""

from pydantic import BaseModel, ConfigDict


class GioHangRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho giỏ hàng."""


class GioHangResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho giỏ hàng."""

    model_config = ConfigDict(from_attributes=True)
