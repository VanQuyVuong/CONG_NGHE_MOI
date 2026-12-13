"""Models nhóm Chatbot: phien_chat, tin_nhan_chat.

Ánh xạ chính xác theo database/shop_cau_long.sql.
"""

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, TIMESTAMP, Text, func
from sqlalchemy.dialects.mysql import BIGINT
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base

if TYPE_CHECKING:
    from app.models.nguoi_dung import NguoiDung


class PhienChat(Base):
    """Bảng phien_chat - phiên hội thoại giữa khách và chatbot."""

    __tablename__ = "phien_chat"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    nguoi_dung_id: Mapped[int | None] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("nguoi_dung.id", ondelete="CASCADE"),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, nullable=False, server_default=func.current_timestamp()
    )

    nguoi_dung: Mapped["NguoiDung | None"] = relationship(back_populates="phien_chat")
    tin_nhan: Mapped[list["TinNhanChat"]] = relationship(
        back_populates="phien_chat", cascade="all, delete-orphan"
    )


class TinNhanChat(Base):
    """Bảng tin_nhan_chat - nội dung từng tin nhắn trong phiên chat."""

    __tablename__ = "tin_nhan_chat"

    id: Mapped[int] = mapped_column(BIGINT(unsigned=True), primary_key=True, autoincrement=True)
    phien_chat_id: Mapped[int] = mapped_column(
        BIGINT(unsigned=True),
        ForeignKey("phien_chat.id", ondelete="CASCADE"),
        nullable=False,
    )
    nguoi_gui: Mapped[str] = mapped_column(
        Enum("khach", "bot", name="nguoi_gui_chat_enum"),
        nullable=False,
    )
    noi_dung: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP, nullable=False, server_default=func.current_timestamp()
    )

    phien_chat: Mapped["PhienChat"] = relationship(back_populates="tin_nhan")
