"""Schemas cho nhóm Thanh toán (Stripe & COD).

Người phụ trách: Vỹ
"""

from pydantic import BaseModel, ConfigDict


class ThanhToanRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) cho thanh toán."""


class ThanhToanResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) cho thanh toán."""

    model_config = ConfigDict(from_attributes=True)
