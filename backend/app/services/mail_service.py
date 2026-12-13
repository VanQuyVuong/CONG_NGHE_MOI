"""Service gửi email qua Mailtrap (fastapi-mail).

Người phụ trách: Vương
Lưu ý: Thiếu cấu hình MAIL_* thì server vẫn khởi động bình thường, chỉ báo lỗi khi gọi gửi mail.
"""


class MailService:
    """Khung gửi email xác thực tài khoản, quên mật khẩu và xác nhận đơn hàng."""
