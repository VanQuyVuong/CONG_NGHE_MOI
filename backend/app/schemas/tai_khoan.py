"""Schemas cho nhóm Tài khoản & Xác thực.

Người phụ trách: Vương
"""

from pydantic import BaseModel, ConfigDict


class TaiKhoanRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho tài khoản / xác thực."""


class TaiKhoanResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho tài khoản / hồ sơ."""

    model_config = ConfigDict(from_attributes=True)
