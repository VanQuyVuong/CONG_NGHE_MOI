"""Schemas cho nhóm Chatbot tư vấn sản phẩm.

Người phụ trách: Phúc
"""

from pydantic import BaseModel, ConfigDict


class ChatbotRequestBase(BaseModel):
    """Lớp khung dữ liệu đầu vào (Request) khi khách gửi câu hỏi cho chatbot."""


class ChatbotResponseBase(BaseModel):
    """Lớp khung dữ liệu đầu ra (Response) phản hồi từ chatbot."""

    model_config = ConfigDict(from_attributes=True)
