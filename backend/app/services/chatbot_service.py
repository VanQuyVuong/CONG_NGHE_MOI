"""Service xử lý nghiệp vụ Chatbot tư vấn sản phẩm.

Người phụ trách: Phúc
"""

from sqlalchemy.orm import Session


class ChatbotService:
    """Nghiệp vụ phân tích câu hỏi và truy vấn view v_gia_san_pham để tư vấn."""

    def __init__(self, db: Session) -> None:
        self.db = db
