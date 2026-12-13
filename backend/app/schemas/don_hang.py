"""Schemas cho nhóm Đơn hàng.

Người phụ trách: Kim
"""

from pydantic import BaseModel, ConfigDict


class DonHangRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho đơn hàng."""


class DonHangResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho đơn hàng."""

    model_config = ConfigDict(from_attributes=True)
