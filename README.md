# Badminton Shop — Hệ Thống Quản Lý & Bán Hàng Shop Cầu Lông

Dự án xây dựng website thương mại điện tử và quản lý cửa hàng chuyên kinh doanh các mặt hàng cầu lông (vợt, giày, trang phục, ống cầu, phụ kiện), tích hợp thanh toán trực tuyến **Stripe**, đăng nhập mạng xã hội (**Google / Facebook**), thông báo email tự động (**Mailtrap**) và **Trợ lý AI Chatbot** tư vấn sản phẩm theo dữ liệu thời gian thực.

---

## 1. Thông Tin Dự Án & Nhóm Thực Hiện

- **Tên dự án:** Badminton Shop
- **Thời gian thực hiện:** 3 tuần (`11/12/2026` – `01/01/2027`)
- **Thành viên nhóm (5 người):** Vương *(Trưởng nhóm)*, Phúc, Đạt, Vỹ, Kim

---

## 2. Công Nghệ Sử Dụng (Tech Stack)

| Thành phần | Công nghệ | Vai trò chính |
| :--- | :--- | :--- |
| **Frontend** | ReactJS (Vite, TailwindCSS, React Router, Axios) | Giao diện mua sắm (Customer), trang quản trị (Admin) và khung chat AI |
| **Core Backend** | Laravel (PHP, Sanctum, Socialite) | RESTful API nghiệp vụ cửa hàng, phân quyền, OAuth2, đơn hàng, thanh toán, gửi mail |
| **AI Chatbot Service** | FastAPI (Python, SQLAlchemy, Google Gemini API) | Microservice xử lý hội thoại tự nhiên, dùng **Function Calling** truy vấn sản phẩm thật |
| **Database** | MySQL | Lưu trữ dữ liệu tập trung (quản lý schema thống nhất qua **Laravel Migration**) |
| **Authentication** | Email/Password + OAuth2 (Google, Facebook) | Đăng ký, đăng nhập truyền thống và đăng nhập nhanh qua tài khoản mạng xã hội |
| **Email Service** | Mailtrap (SMTP) | Gửi email xác thực tài khoản, đặt lại mật khẩu và xác nhận đơn hàng |
| **Payment Gateway** | Stripe (+ COD) | Thanh toán thẻ quốc tế qua Stripe Checkout/Webhook và thanh toán khi nhận hàng |

---

## 3. Kiến Trúc Hệ Thống

```mermaid
flowchart LR
    User["Customer / Admin"] --> FE["Frontend (ReactJS + Vite)"]

    FE -->|"REST API (Auth, Cart, Order, Admin)"| BE["Core Backend (Laravel)"]
    FE -->|"POST /api/chat"| AI["Chatbot Service (FastAPI)"]

    BE -->|"Read / Write + Migrations"| DB[("MySQL Database")]
    AI -->|"Read-Only SELECT (Products, Promotions)"| DB

    BE -->|"OAuth2"| OAuth["Google / Facebook"]
    BE -->|"Checkout & Webhook"| Stripe["Stripe Payment"]
    BE -->|"SMTP"| Mail["Mailtrap"]
    AI -->|"Function Calling"| LLM["Gemini API"]
```

### Cơ chế hoạt động của AI Chatbot (Trợ lý bán hàng)
Để đảm bảo chatbot **trả lời đúng sản phẩm thực tế đang bán** (không tự bịa tên sản phẩm hoặc sai giá):
1. Khách hàng đặt câu hỏi tự nhiên (kèm tối đa 6–10 tin nhắn gần nhất để giữ ngữ cảnh hội thoại nối tiếp), ví dụ:
   - *"Shop đang có những mẫu vợt nào giảm giá?"*
   - *"Tìm giúp mình giày cầu lông trong tầm giá 1 triệu đến 1.8 triệu."* → *"Mẫu đầu tiên còn size 42 không?"*
2. **FastAPI** kiểm tra giới hạn tần suất (Rate Limit) & độ dài câu hỏi, sau đó gửi hội thoại kèm khai báo công cụ (`search_discounted_products`, `filter_products_by_price_range`, `get_product_variants`) tới **Gemini API**.
3. Mô hình chỉ trích xuất bộ lọc chuẩn vào Pydantic Schema (`category`, `min_price`, `max_price`, `on_sale=True`, `variant_spec`); **FastAPI** dùng SQLAlchemy truy vấn tham số hóa trên **MySQL** (`stock > 0`, tuyệt đối không cho LLM tự sinh câu SQL thô).
4. Kết quả sản phẩm thật (tên, giá gốc, giá khuyến mãi, biến thể còn hàng, đường dẫn ghép từ `FRONTEND_URL`) được trả về cho khách hàng trên khung chat.

---

## 4. Phạm Vi Chức Năng Theo Actor

### 4.1. Customer (Khách hàng)
- **Tài khoản & Bảo mật:**
  - Đăng ký, đăng nhập bằng `Email / Password`.
  - Đăng nhập một chạm qua **Google (Gmail)** và **Facebook**.
  - Quên mật khẩu / đặt lại mật khẩu qua email (**Mailtrap**).
  - Cập nhật thông tin cá nhân và địa chỉ nhận hàng.
- **Khám phá & Tìm kiếm sản phẩm:**
  - Xem danh sách sản phẩm theo danh mục (Vợt, Giày, Quần áo, Phụ kiện) và thương hiệu.
  - Tìm kiếm theo từ khóa, lọc theo khoảng giá, lọc sản phẩm đang giảm giá.
  - Xem chi tiết sản phẩm và chọn **biến thể cơ bản** (size giày/áo, thông số vợt như `3U/4U`, tồn kho tương ứng).
- **Giỏ hàng & Thanh toán:**
  - Thêm/sửa/xóa biến thể sản phẩm trong giỏ hàng, kiểm tra tồn kho thực tế.
  - Áp dụng giá khuyến mãi trực tiếp trên sản phẩm hoặc nhập mã giảm giá (`Voucher`).
  - Đặt hàng với 2 phương thức: **Thanh toán trực tuyến qua Stripe** hoặc **COD (Thanh toán khi nhận hàng)**.
  - Nhận email xác nhận chi tiết đơn hàng tự động qua **Mailtrap**.
- **Đơn hàng & Trợ lý AI:**
  - Theo dõi trạng thái đơn hàng và xem lịch sử mua hàng.
  - Tương tác với **AI Chatbot** để hỏi sản phẩm đang khuyến mãi, lọc sản phẩm đúng tầm giá và chuyển thẳng tới trang chi tiết sản phẩm.

### 4.2. Admin (Quản trị viên)
- **Thống kê tổng quan (Dashboard):** Xem tổng doanh thu, số đơn hàng mới, trạng thái thanh toán và top sản phẩm bán chạy.
- **Quản lý danh mục & thương hiệu:** Thêm, sửa, ẩn/hiện các nhóm mặt hàng cầu lông và hãng sản xuất.
- **Quản lý sản phẩm & biến thể:** CRUD sản phẩm, hình ảnh, cấu hình biến thể (size/thông số, giá gốc, giá giảm, số lượng tồn kho).
- **Quản lý khuyến mãi / Voucher:** Thiết lập mã giảm giá theo phần trăm hoặc số tiền cố định, giới hạn thời gian và số lượt dùng.
- **Quản lý đơn hàng:** Duyệt đơn, tách bạch trạng thái vận chuyển (`order_status`: `pending` → `confirmed` → `shipping` → `completed` / `cancelled`) và trạng thái thanh toán (`payment_status`: `unpaid`, `paid`, `failed`, `refunded`); đối soát giao dịch Stripe.
- **Quản lý người dùng:** Xem danh sách khách hàng, khóa/mở khóa tài khoản vi phạm.

---

## 5. Thiết Kế Dữ Liệu, Nghiệp Vụ & Bảo Mật Cốt Lõi

### 5.1. Nhóm bảng MySQL trọng tâm
Toàn bộ schema chỉ được khởi tạo và cập nhật qua **Laravel Migrations** trong `backend-laravel/`:
- **Người dùng & Xác thực:** `users` (`role`: `customer`/`admin`, `provider`, `provider_id`, `is_locked`), `password_reset_tokens`, `personal_access_tokens`.
- **Danh mục & Sản phẩm:** `categories`, `brands`, `products` (`slug`, `base_price`, `sale_price`, `is_active`), `product_images`, `product_variants` (`sku`, `size_or_spec`, `price_override`, `stock`).
- **Khuyến mãi & Đơn hàng:** `vouchers` (`code`, `discount_type`, `discount_value`, `min_order_amount`, `usage_limit`, `used_count`, `expires_at`), `orders` (`user_id`, `voucher_id`, `total_amount`, `payment_method`, `payment_status`, `order_status`, `stripe_session_id`), `order_items` (`order_id`, `product_variant_id`, `quantity`, `unit_price`).

> **Quy ước tiền tệ (`VND`):** Lưu giá trị tiền bằng số nguyên `BIGINT UNSIGNED` (VNĐ). Khi gọi Stripe API với `currency = 'vnd'`, lưu ý `VND` là **zero-decimal currency** (truyền nguyên số tiền như `1500000`, **không** nhân `100` như `USD`; hạn mức Stripe tối đa `99.999.999đ`/giao dịch).

### 5.2. Cơ chế giữ tồn kho (Stock Reservation) khi thanh toán
- Khi khách đặt hàng (**COD** hoặc **Stripe**), Backend mở DB Transaction + khóa bản ghi biến thể (`SELECT ... FOR UPDATE`), kiểm tra `stock >= quantity`, trừ kho và lượt dùng `Voucher` ngay khi tạo đơn.
- Với đơn **Stripe Checkout**: thiết lập phiên thanh toán hết hạn sau **30 phút** (`expires_at`).
  - Nhận webhook `checkout.session.completed` → cập nhật `payment_status = paid`.
  - Nhận webhook `checkout.session.expired` (khách thoát không trả tiền) → tự động chuyển `order_status = cancelled` và **hoàn lại tồn kho + lượt dùng Voucher**.

### 5.3. Nguyên tắc bảo mật bắt buộc
- **Phân quyền tối thiểu trên MySQL (Least Privilege):** Service `chatbot-fastapi` bắt buộc dùng tài khoản MySQL riêng (`chatbot_ro`) chỉ có quyền `SELECT` trên các bảng công khai (`categories`, `brands`, `products`, `product_images`, `product_variants`). Tuyệt đối không dùng `root` và không cấp quyền đọc bảng `users`, `orders`, `password_reset_tokens`.
- **Chống lạm dụng Chatbot & Prompt Injection:** Endpoint `POST /api/chat` phải áp dụng **Rate Limiting** (mặc định `15 requests/phút/IP`), giới hạn độ dài tin nhắn (`<= 500 ký tự`) và số lượt lịch sử gửi kèm để bảo vệ quota `GEMINI_API_KEY`. Chỉ truy vấn DB qua ORM/Parameterized Query từ bộ lọc đã validate.
- **Bảo mật OAuth2 cho SPA:** Khi xử lý xong callback từ Google/Facebook tại `:8000`, không truyền trực tiếp Bearer Token trên URL redirect về `:5173`. Sử dụng **Sanctum SPA Cookie** hoặc **One-time Exchange Code** (hết hạn sau 60 giây) để Frontend đổi lấy token; xử lý trường hợp trùng email hoặc tài khoản Facebook không chia sẻ email.
- **Toàn vẹn Thanh toán & Webhook:** Laravel luôn tự tính lại giá sản phẩm và điều kiện `Voucher` từ DB (không tin dữ liệu tổng tiền từ client); bắt buộc xác thực chữ ký `Stripe-Signature` và đảm bảo tính **Idempotency** theo `stripe_session_id` (tránh cộng/trừ trùng khi Stripe gửi lại webhook).

---

## 6. Cấu Trúc Thư Mục Dự Kiến

```text
CONG_NGHE_MOI/
├── backend-laravel/        # Core REST API (Laravel: Auth, OAuth, Products, Orders, Stripe, Mailtrap)
├── chatbot-fastapi/        # AI Assistant Microservice (FastAPI + Gemini Function Calling + MySQL Read-Only)
├── frontend/               # Giao diện Customer & Admin (ReactJS + Vite + TailwindCSS)
└── README.md               # Tài liệu tổng quan dự án
```

---

## 7. Hướng Dẫn Cài Đặt & Cấu Hình Môi Trường

### Yêu cầu hệ thống
- **PHP** >= 8.2, **Composer**
- **Python** >= 3.10
- **Node.js** >= 20.x, **npm**
- **MySQL** >= 8.0
- **Stripe CLI** *(dùng để forward webhook khi test thanh toán ở local)*

### 7.1. Cấu hình Core Backend (`backend-laravel/.env`)

```bash
cd backend-laravel
composer install
cp .env.example .env
php artisan key:generate
```

Cập nhật các biến môi trường quan trọng trong `backend-laravel/.env`:

```env
APP_NAME="Badminton Shop"
APP_URL=http://localhost:8000
FRONTEND_URL=http://localhost:5173

# MySQL Database
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=badminton_shop
DB_USERNAME=root
DB_PASSWORD=

# Google & Facebook OAuth2 (Laravel Socialite)
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret
GOOGLE_REDIRECT_URI=http://localhost:8000/api/auth/google/callback

FACEBOOK_CLIENT_ID=your_facebook_app_id
FACEBOOK_CLIENT_SECRET=your_facebook_app_secret
FACEBOOK_REDIRECT_URI=http://localhost:8000/api/auth/facebook/callback

# Mailtrap SMTP
MAIL_MAILER=smtp
MAIL_HOST=sandbox.smtp.mailtrap.io
MAIL_PORT=2525
MAIL_USERNAME=your_mailtrap_username
MAIL_PASSWORD=your_mailtrap_password
MAIL_ENCRYPTION=tls
MAIL_FROM_ADDRESS="no-reply@badmintonshop.local"
MAIL_FROM_NAME="${APP_NAME}"

# Stripe Payment
STRIPE_KEY=pk_test_your_publishable_key
STRIPE_SECRET=sk_test_your_secret_key
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret
```

Chạy migration, tạo liên kết thư mục ảnh, nạp dữ liệu mẫu và khởi động server:

```bash
php artisan migrate --seed
php artisan storage:link
php artisan serve --port=8000
```

Mở thêm một terminal chạy **Stripe CLI** để nhận webhook thanh toán ở môi trường local (copy `whsec_...` in ra màn hình điền vào `STRIPE_WEBHOOK_SECRET`):

```bash
stripe listen --forward-to localhost:8000/api/webhooks/stripe
```

### 7.2. Cấu hình AI Chatbot Service (`chatbot-fastapi/.env`)

Tạo tài khoản MySQL chỉ đọc (`chatbot_ro`) cho Chatbot trước khi chạy service:

```sql
CREATE USER IF NOT EXISTS 'chatbot_ro'@'127.0.0.1' IDENTIFIED BY 'chatbot_readonly_pass';
GRANT SELECT ON badminton_shop.categories TO 'chatbot_ro'@'127.0.0.1';
GRANT SELECT ON badminton_shop.brands TO 'chatbot_ro'@'127.0.0.1';
GRANT SELECT ON badminton_shop.products TO 'chatbot_ro'@'127.0.0.1';
GRANT SELECT ON badminton_shop.product_images TO 'chatbot_ro'@'127.0.0.1';
GRANT SELECT ON badminton_shop.product_variants TO 'chatbot_ro'@'127.0.0.1';
FLUSH PRIVILEGES;
```

Cài đặt môi trường Python:

```bash
cd chatbot-fastapi
python -m venv .venv
# Windows PowerShell (nếu bị chặn script, chạy trước: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass):
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
```

Cập nhật `chatbot-fastapi/.env`:

```env
DATABASE_URL=mysql+pymysql://chatbot_ro:chatbot_readonly_pass@127.0.0.1:3306/badminton_shop
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
FRONTEND_URL=http://localhost:5173
CORS_ORIGINS=http://localhost:5173
CHAT_RATE_LIMIT=15/minute
CHAT_MAX_INPUT_CHARS=500
```

Khởi động FastAPI server:

```bash
uvicorn app.main:app --reload --port 8001
```

### 7.3. Cấu hình Frontend (`frontend/.env`)

```bash
cd frontend
npm install
cp .env.example .env
```

Cập nhật `frontend/.env`:

```env
VITE_API_BASE_URL=http://localhost:8000/api
VITE_CHATBOT_API_URL=http://localhost:8001/api
VITE_STRIPE_PUBLIC_KEY=pk_test_your_publishable_key
```

Khởi động giao diện phát triển:

```bash
npm run dev
```

---

## 8. Phân Công Nhiệm Vụ (5 Thành Viên)

> *Ghi chú: Trưởng nhóm (**Vương**) gán tên cụ thể của 4 thành viên (**Phúc, Đạt, Vỹ, Kim**) vào các vị trí 2–5 theo sở trường.*

| Vị trí / Thành viên | Vai trò | Nhiệm vụ phụ trách chính |
| :--- | :--- | :--- |
| **Vương** *(Trưởng nhóm)* | Tech Lead / Backend Core | Thiết kế DB Schema & Laravel Migrations; xây dựng Auth (`User/Pass`, `Google`, `Facebook` qua one-time code/cookie), phân quyền `Admin/Customer`, cấu hình **Mailtrap**; quản lý nhánh Git & review code. |
| **Thành viên 2** *(Phúc / Đạt / Vỹ / Kim)* | Backend E-Commerce & Payment | Xây dựng API Danh mục, Sản phẩm, Biến thể, Voucher/Giảm giá, Giỏ hàng, Đơn hàng (giữ tồn kho Transaction); tích hợp **Stripe** (Checkout Session 30 phút, Webhook `completed`/`expired`) + COD. |
| **Thành viên 3** *(Phúc / Đạt / Vỹ / Kim)* | AI Engineer (FastAPI) & Hỗ trợ tích hợp | Xây dựng service **FastAPI** kết nối MySQL qua user `chatbot_ro`; thiết kế **Function Calling** lọc sản phẩm giảm giá/tầm giá/biến thể, Rate Limit bảo vệ API key và tối ưu prompt tư vấn. |
| **Thành viên 4** *(Phúc / Đạt / Vỹ / Kim)* | Frontend (Customer Storefront) | Xây dựng giao diện khách hàng: Trang chủ, bộ lọc/tìm kiếm sản phẩm, chi tiết biến thể, giỏ hàng, luồng thanh toán Stripe/COD, đăng nhập OAuth, lịch sử đơn và widget Chatbot. |
| **Thành viên 5** *(Phúc / Đạt / Vỹ / Kim)* | Frontend (Admin Dashboard) & QA | Xây dựng giao diện Admin: Dashboard thống kê, CRUD danh mục/sản phẩm/biến thể/voucher, quản lý đơn hàng (`order_status` & `payment_status`) & người dùng; kiểm thử E2E và dữ liệu demo. |

---

## 9. Lộ Trình Thực Hiện 3 Tuần (`11/12/2026` – `01/01/2027`)

| Giai đoạn | Thời gian | Mục tiêu trọng tâm (Deliverables) |
| :--- | :--- | :--- |
| **Tuần 1: Nền tảng, API Contract & Core CRUD** | `11/12/2026` – `17/12/2026` | - **48h đầu (11–12/12):** Khởi tạo 3 module, chốt cứng **Laravel Migrations + Seeder mẫu** và tài liệu **API Contract (Postman/OpenAPI)** để cả 5 thành viên làm song song không chờ nhau.<br>- Hoàn thành đăng ký/đăng nhập (`User/Pass` + ưu tiên **Google OAuth** trước, **Facebook OAuth** chạy Dev/Tester Mode) và gửi mail **Mailtrap**.<br>- Hoàn thành API & giao diện Admin/Customer cho Danh mục, Sản phẩm, Biến thể. |
| **Tuần 2: Đơn hàng, Stripe & AI Chatbot** | `18/12/2026` – `24/12/2026` | - Hoàn thiện Giỏ hàng, áp mã Voucher, tạo Đơn hàng (**COD** & **Stripe Checkout + Webhook** kèm cơ chế giữ/hoàn kho sau 30 phút) và mail xác nhận đơn.<br>- Hoàn thiện **FastAPI Chatbot** (user `chatbot_ro`, Rate Limit, giữ ngữ cảnh hội thoại) truy vấn đúng sản phẩm giảm giá và tầm giá trên dữ liệu thật.<br>- Tích hợp khung chat AI lên giao diện ReactJS. |
| **Tuần 3: Quản trị, Kiểm thử & Hoàn thiện** | `25/12/2026` – `01/01/2027` | - Hoàn thiện Admin Dashboard thống kê, quản lý đơn hàng/thanh toán và khóa tài khoản vi phạm.<br>- Kiểm thử toàn bộ luồng nghiệp vụ & bảo mật (OAuth exchange, Mailtrap, Stripe test card & expired session, spam/hỏi khó trên Chatbot).<br>- Tối ưu UI/UX, nạp bộ dữ liệu sản phẩm cầu lông thực tế, đóng gói báo cáo và chuẩn bị demo. |


---

## 10. Hướng Dẫn Chạy Khung Dự Án Hiện Tại (FastAPI + React + MySQL trên Windows)

> **Lưu ý:** Phần bổ sung này mô tả đúng khung dự án thực tế vừa khởi tạo trong `backend/` (FastAPI), `frontend/` (React + Vite) và `database/shop_cau_long.sql` (16 bảng + 1 view `v_gia_san_pham`).

### 10.1. Import cơ sở dữ liệu MySQL (`database/shop_cau_long.sql`)
- **Cách 1 (MySQL Workbench):** Mở MySQL Workbench → kết nối vào MySQL 8 → chọn `File -> Open SQL Script...` → chọn `database/shop_cau_long.sql` → bấm chạy (`Execute`).
- **Cách 2 (Windows PowerShell / CMD):** Nếu `mysql.exe` đã có trong `PATH` (hoặc dùng đường dẫn đầy đủ như `"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"`):
  ```powershell
  mysql -u root -p < database/shop_cau_long.sql
  ```

### 10.2. Cài đặt và chạy Backend (`backend/` — cổng `8000`)
Mở PowerShell tại thư mục gốc `CONG_NGHE_MOI`:
```powershell
cd backend
python -m venv .venv
# Nếu PowerShell chặn chạy script kích hoạt:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Chỉnh `DATABASE_URL` trong `backend/.env` khớp với tài khoản MySQL máy bạn (các khóa Google, Facebook, Mailtrap, Stripe có thể để mẫu, server vẫn khởi động bình thường). Sau đó chạy:
```powershell
uvicorn app.main:app --reload --port 8000
```
Kiểm tra nhanh:
- Swagger UI: `http://localhost:8000/docs`
- Health server: `http://localhost:8000/api/v1/health`
- Health MySQL: `http://localhost:8000/api/v1/health/db`
- Chạy test tự động: `pytest`

### 10.3. Cài đặt và chạy Frontend (`frontend/` — cổng `5173`)
Mở một cửa sổ PowerShell mới tại thư mục gốc `CONG_NGHE_MOI`:
```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run dev
```
Truy cập giao diện tại: `http://localhost:5173` (build sản phẩm bằng `npm run build`).
