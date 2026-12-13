"""Schemas cho nhóm Danh mục sản phẩm.

Người phụ trách: Đạt
"""

from pydantic import BaseModel, ConfigDict


class DanhMucRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho danh mục."""


class DanhMucResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho danh mục."""

    model_config = ConfigDict(from_attributes=True)
