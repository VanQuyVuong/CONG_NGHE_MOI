"""Schemas cho nhóm Địa chỉ giao hàng.

Người phụ trách: Kim
"""

from pydantic import BaseModel, ConfigDict


class DiaChiRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho địa chỉ giao hàng."""


class DiaChiResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho địa chỉ giao hàng."""

    model_config = ConfigDict(from_attributes=True)
