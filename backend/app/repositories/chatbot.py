"""Repository truy vấn CSDL cho nhóm Chatbot (phien_chat, tin_nhan_chat, v_gia_san_pham).

Người phụ trách: Phúc
"""

from sqlalchemy.orm import Session


class ChatbotRepository:
    """Chứa các hàm truy vấn phiên chat, tin nhắn và đọc view v_gia_san_pham."""

    def __init__(self, db: Session) -> None:
        self.db = db
