"""Khởi tạo kết nối SQLAlchemy 2 tới MySQL.

Quy ước dự án:
- KHÔNG dùng Base.metadata.create_all() và KHÔNG dùng Alembic.
- Toàn bộ bảng và view được tạo từ file database/shop_cau_long.sql.
"""

from collections.abc import Generator
from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings


class Base(DeclarativeBase):
    """Lớp cơ sở cho tất cả model SQLAlchemy 2."""


engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=1800,
    echo=False,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    class_=Session,
)


def get_db() -> Generator[Session, None, None]:
    """Dependency cung cấp phiên làm việc CSDL cho mỗi request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def kiem_tra_ket_noi_db() -> tuple[bool, str]:
    """Thử truy vấn nhẹ để kiểm tra kết nối MySQL."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True, "Kết nối cơ sở dữ liệu MySQL thành công."
    except Exception as exc:  # noqa: BLE001
        return False, f"Không thể kết nối cơ sở dữ liệu MySQL: {exc}"
