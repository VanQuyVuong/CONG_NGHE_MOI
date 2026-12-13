"""Router Chatbot tư vấn sản phẩm cầu lông.

Người phụ trách: Phúc
"""

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.core.response import chua_trien_khai

router = APIRouter(prefix="/chatbot", tags=["Chatbot"])


@router.post("/hoi")
def hoi_chatbot() -> JSONResponse:
    """Gửi câu hỏi tới chatbot và nhận gợi ý sản phẩm từ view v_gia_san_pham."""
    return chua_trien_khai("Hỏi đáp Chatbot", "Phúc")


@router.get("/phien/{phien_chat_id}")
def lich_su_phien_chat(phien_chat_id: int) -> JSONResponse:  # noqa: ARG001
    """Lấy lịch sử tin nhắn của một phiên chat."""
    return chua_trien_khai("Lịch sử phiên chat", "Phúc")
