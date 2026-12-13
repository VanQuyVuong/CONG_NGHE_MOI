# Review 02 — Cập nhật tài liệu mô tả dự án sang FastAPI + React

- **Ngày thực hiện:** 14/12/2026
- **File tài liệu được tạo/cập nhật:** `docs/mo-ta-du-an.md` (chuyển đổi & cập nhật từ file PDF gốc `docs/Mô tả dự án web shop cầu lông.pdf`, giữ nguyên file PDF cũ không xóa/ghi đè).
- **Phạm vi:** Chỉ cập nhật tài liệu, không chỉnh sửa bất kỳ file code nào trong `backend/` hoặc `frontend/`.

---

## 1. Các mục đã sửa (từ gì thành gì)

| Mục | Nội dung cũ (trong bản PDF gốc / đặc tả cũ) | Nội dung mới (trong `docs/mo-ta-du-an.md`) |
| :--- | :--- | :--- |
| **Công nghệ tổng quát** | Laravel (backend), ReactJS (frontend), MySQL | **FastAPI** (backend), **React** (frontend), **MySQL** (cơ sở dữ liệu) |
| **Mục 1 — Bảng yêu cầu (Admin)** | Chặn API admin ở backend (Laravel Middleware) | Kiểm tra phân quyền admin trong `app/core/deps.py` (`yeu_cau_quan_tri`) |
| **Mục 1 — Bảng yêu cầu (OAuth)** | Laravel Socialite và đăng nhập thường | **Authlib** (Google, Facebook) và đăng nhập thường (`bcrypt` + JWT `PyJWT`) |
| **Mục 1 — Bảng yêu cầu (Mail)** | Laravel Mail, cấu hình SMTP Mailtrap | **fastapi-mail** (SMTP Mailtrap) |
| **Mục 4 — Cấu trúc thư mục** | 1 cây thư mục Laravel (`app/Http/Controllers`, `Models`, `Services/ChatbotService.php`, `routes/api.php`) | 2 phần rõ ràng (**tổng quát** và **chi tiết**) theo cây thư mục thật của `backend/` (FastAPI) và `frontend/` (React + Vite), thể hiện kiến trúc phân lớp `routers -> services -> repositories -> models` kèm `schemas`, `core` và phân công **Vương, Đạt, Kim, Vỹ, Phúc** |
| **Mục "Nếu chọn FastAPI hoặc Vue"** | (Nếu có ở bản nháp cũ) | Đã loại bỏ hoàn toàn |
| **Mục 5 — Quy chuẩn chung** | Laravel Sanctum | **JWT (`PyJWT`)**, giữ nguyên header `Authorization: Bearer <token>`; chuẩn hóa tên hàm `lay_danh_sach`, `lay_chi_tiet`, `tao`, `cap_nhat`, `xoa` |
| **Mục 5 — Gom đường dẫn** | `routes/api.php` | Backend gắn toàn bộ router tập trung trong `app/main.py` (tiền tố `/api/v1`); Frontend giữ nguyên `frontend/src/api/endpoints.js` |
| **Mục 5 — Thư viện & hàm chính** | Các facade/helper của PHP/Laravel | Ghi rõ bộ hàm Python thực tế: `bcrypt.hashpw`/`bcrypt.checkpw`, `jwt.encode`/`jwt.decode`, `authorize_redirect`/`authorize_access_token` (`Authlib`), `FastMail.send_message`, SQLAlchemy transaction + `with_for_update()`, `stripe.checkout.Session.create`, `stripe.Webhook.construct_event` |
| **Mục 7 — Quên mật khẩu** | Không nêu rõ cơ chế token | Dùng **JWT hết hạn ngắn**, chỉ dùng được một lần, **không thêm bảng mới** vào CSDL |
| **Mục 7 — Chatbot** | `Str::ascii`, `config/chatbot.php` | Hàm Python bỏ dấu tiếng Việt dùng `unicodedata` (xử lý riêng chữ `đ`/`Đ`), từ điển từ khóa đặt tại `app/core/chatbot_data.py`, truy vấn view `v_gia_san_pham` |

### Các nội dung đã giữ nguyên theo yêu cầu
- Chức năng khách hàng (Mục 2) và chức năng admin (Mục 3).
- Đường dẫn API (`/api/v1/...`) khớp giữa `backend/app/routers/` và `frontend/src/api/endpoints.js`.
- Phân công 5 thành viên: **Vương, Đạt, Kim, Vỹ, Phúc**.
- Danh sách 16 bảng và 1 view `v_gia_san_pham` trong `database/shop_cau_long.sql` (kèm cột `trinh_do` mới của bảng `san_pham`).
- Kế hoạch 3 tuần, mốc báo cáo cuối kỳ **8/1/2027** và mục **Để không lạc đề**.

---

## 2. Kết quả kiểm tra từ cấm

Đã chạy kiểm tra tìm kiếm không phân biệt hoa thường trong `docs/mo-ta-du-an.md` với danh sách từ: `Laravel`, `Sanctum`, `Socialite`, `php`, `artisan`.
- **Kết quả:** `0` kết quả trùng khớp (**Đạt**, không còn sót từ nào).

---

## 3. Chỗ tài liệu còn chưa khớp với code hiện tại

Do hiện tại dự án mới ở giai đoạn khung (chưa viết nghiệp vụ) và lần này chỉ cập nhật tài liệu, có các điểm khác biệt cần lưu ý để nhóm đồng bộ khi bắt đầu code:

1. **File `backend/app/core/chatbot_data.py` chưa tồn tại trong code:** Tài liệu đã chỉ định đường dẫn này cho phần từ điển từ khóa chatbot; **Phúc** cần tạo file này khi bắt đầu triển khai `ChatbotService`.
2. **Các hàm nghiệp vụ mới chỉ ở mức đặc tả:** Các phương thức chuẩn (`lay_danh_sach`, `lay_chi_tiet`, `tao`, `cap_nhat`, `xoa`) và các lời gọi thư viện (`Authlib`, `FastMail.send_message`, `with_for_update()`, `stripe.checkout.Session.create`, `stripe.Webhook.construct_event`, hàm bỏ dấu `unicodedata`) chưa được viết trong các class khung ở `services/` và `repositories/` (hiện các endpoint nghiệp vụ trả `501`). Riêng `bcrypt.hashpw`, `bcrypt.checkpw`, `jwt.encode`, `jwt.decode` đã có sẵn trong `backend/app/core/security.py`.
3. **File PDF cũ và `README.md` mục 1–9:** File gốc `docs/Mô tả dự án web shop cầu lông.pdf` vẫn giữ nguyên bản cũ; khi nộp báo cáo cuối kỳ nhóm cần xuất lại PDF từ `docs/mo-ta-du-an.md` để khớp với source code FastAPI + React.
