"""Đọc biến môi trường từ file .env bằng pydantic-settings.

Lưu ý: Thiếu khóa Google, Facebook, Mailtrap hoặc Stripe thì server vẫn khởi động bình thường.
"""

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Cấu hình toàn cục cho ứng dụng Backend."""

    APP_NAME: str = "Shop Cầu Lông API"
    APP_ENV: str = "development"
    DEBUG: bool = True

    # Cơ sở dữ liệu MySQL
    DATABASE_URL: str = (
        "mysql+pymysql://root:@127.0.0.1:3306/shop_cau_long?charset=utf8mb4"
    )

    # JWT
    JWT_SECRET: str = "dev-secret-key-khong-dung-cho-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60

    # Frontend URL cho CORS và redirect
    FRONTEND_URL: str = "http://localhost:5173"

    # OAuth2 (tùy chọn khi khởi động)
    GOOGLE_CLIENT_ID: str | None = None
    GOOGLE_CLIENT_SECRET: str | None = None
    FACEBOOK_CLIENT_ID: str | None = None
    FACEBOOK_CLIENT_SECRET: str | None = None

    # Mailtrap SMTP (tùy chọn khi khởi động)
    MAIL_USERNAME: str | None = None
    MAIL_PASSWORD: str | None = None
    MAIL_FROM: str = "no-reply@shopcaulong.local"
    MAIL_PORT: int = 2525
    MAIL_SERVER: str = "sandbox.smtp.mailtrap.io"
    MAIL_STARTTLS: bool = True
    MAIL_SSL_TLS: bool = False

    # Stripe (tùy chọn khi khởi động)
    STRIPE_SECRET_KEY: str | None = None
    STRIPE_WEBHOOK_SECRET: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Trả về đối tượng Settings được cache dùng chung toàn ứng dụng."""
    return Settings()


settings = get_settings()
