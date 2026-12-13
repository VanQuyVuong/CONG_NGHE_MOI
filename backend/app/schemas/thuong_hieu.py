"""Schemas cho nhóm Thương hiệu.

Người phụ trách: Đạt
"""

from pydantic import BaseModel, ConfigDict


class ThuongHieuRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho thương hiệu."""


class ThuongHieuResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho thương hiệu."""

    model_config = ConfigDict(from_attributes=True)
