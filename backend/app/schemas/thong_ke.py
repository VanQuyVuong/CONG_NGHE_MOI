"""Schemas cho nhóm Thống kê quản trị.

Người phụ trách: Vỹ
"""

from pydantic import BaseModel, ConfigDict


class ThongKeRequestBase(BaseModel):
    """Lớp khung bộ lọc đầu vào (Request) cho thống kê."""


class ThongKeResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho thống kê."""

    model_config = ConfigDict(from_attributes=True)
