# Mô tả dự án web shop cầu lông

Báo cáo cuối kỳ: **8/1/2027**.
Công nghệ sử dụng: **FastAPI** (backend), **React** (frontend), **MySQL** (cơ sở dữ liệu).

---

## 1. Yêu cầu của thầy cô và cách làm

| Yêu cầu | Làm thế nào | Coi là xong khi |
| :--- | :--- | :--- |
| Admin riêng, khách riêng | Cột `vai_tro` (`khach_hang`, `quan_tri`), kiểm tra phân quyền admin trong `app/core/deps.py` (`yeu_cau_quan_tri`) | Khách vào trang/API admin bị từ chối (`403`) |
| Đăng nhập Google, Facebook, user/pass | `Authlib` cho Google/Facebook và đăng nhập thường (`bcrypt` + JWT `PyJWT`) | Cả 3 cách đều đăng nhập được |
| Gửi mail (Mailtrap) | `fastapi-mail` cấu hình SMTP Mailtrap | Thư hiện trong hộp thư Mailtrap |
| Thanh toán (Stripe) | Stripe Checkout, chế độ test | Trả bằng thẻ test, đơn chuyển sang đã thanh toán |
| Chatbot | API chat (`/api/v1/chatbot/hoi`), truy vấn view `v_gia_san_pham` | Trả đúng sản phẩm giảm giá, đúng tầm giá |
| Nộp bài | Source code và báo cáo PDF | Người khác tải về chạy được |

---

## 2. Chức năng khách hàng

| Chức năng | Ví dụ |
| :--- | :--- |
| Đăng ký, đăng nhập, quên mật khẩu | Bấm "Đăng nhập bằng Google" hoặc đặt lại mật khẩu qua email |
| Xem, tìm, lọc sản phẩm | Lọc vợt Yonex giá dưới 2 triệu |
| Giỏ hàng | Thêm 2 ống cầu, sửa còn 1 |
| Đặt hàng và thanh toán | Chọn địa chỉ, trả qua Stripe (hoặc COD) |
| Theo dõi, hủy đơn | Hủy đơn khi còn ở trạng thái `cho_xu_ly` |
| Hỏi chatbot | "Giày nào đang giảm giá?" |

---

## 3. Chức năng admin

| Chức năng | Ví dụ |
| :--- | :--- |
| Quản lý sản phẩm, biến thể, ảnh, kho | Thêm vợt có 2 loại 3U và 4U |
| Quản lý danh mục, thương hiệu | Thêm thương hiệu Victor |
| Quản lý khuyến mãi | Giảm 10% cho giày từ 1/1 đến 7/1 |
| Quản lý đơn hàng | Chuyển đơn sang `dang_giao` |
| Quản lý khách hàng | Khóa tài khoản vi phạm (`dang_hoat_dong = false`) |
| Thống kê | Doanh thu theo tháng |

---

## 4. Cấu trúc thư mục

Không cần tách thư mục chatbot riêng. Chatbot là một phần của backend (`routers/chatbot.py`, `services/chatbot_service.py`, `repositories/chatbot.py`) và frontend (`components/ChatBox.jsx`).

### 4.1. Cấu trúc tổng quát

```text
CONG_NGHE_MOI/
├── backend/                     # Backend API (FastAPI + SQLAlchemy 2 + PyMySQL)
│   ├── app/
│   │   ├── main.py              # Khởi tạo app, CORS, gắn toàn bộ router (/api/v1)
│   │   ├── core/                # Cấu hình, kết nối CSDL, bảo mật JWT/bcrypt, deps, response
│   │   ├── models/              # 16 model bảng + 1 view chỉ đọc v_gia_san_pham
│   │   ├── schemas/             # Pydantic Request / Response cho 11 nhóm chức năng
│   │   ├── repositories/        # Tầng truy vấn CSDL (SQLAlchemy)
│   │   ├── services/            # Tầng xử lý nghiệp vụ (gồm mail, stripe, chatbot)
│   │   ├── routers/             # Tầng HTTP endpoint (khách hàng & admin/)
│   │   └── templates/email/     # Mẫu email HTML gửi qua Mailtrap
│   ├── tests/                   # Kiểm thử tự động bằng pytest
│   ├── requirements.txt         # Danh sách thư viện Python và phiên bản cố định
│   └── .env.example             # Mẫu biến môi trường (file .env thật không đưa lên Git)
├── frontend/                    # Giao diện khách hàng & quản trị (React + Vite + TailwindCSS)
│   └── src/
│       ├── api/                 # endpoints.js, axiosClient.js và 7 file *Api.js
│       ├── context/             # AuthContext.jsx, CartContext.jsx
│       ├── routes/              # AppRoutes.jsx, ProtectedRoute.jsx, AdminRoute.jsx
│       ├── layouts/             # ClientLayout.jsx, AdminLayout.jsx
│       ├── components/          # ChatBox.jsx, PageHeader.jsx
│       └── pages/               # auth/, client/, admin/
├── database/
│   └── shop_cau_long.sql        # Schema chuẩn: 16 bảng + 1 view v_gia_san_pham
├── docs/                        # Tài liệu mô tả, báo cáo và các file review
├── .gitignore
└── README.md                    # Hướng dẫn cài đặt và chạy dự án
```

### 4.2. Cấu trúc chi tiết & phân công theo kiến trúc phân lớp

Kiến trúc backend tuân theo luồng: **`routers` → `services` → `repositories` → `models`** (kèm `schemas` kiểm tra dữ liệu vào/ra và `core` dùng chung). Router không viết truy vấn CSDL trực tiếp.

```text
backend/app/
├── main.py                                  # Gắn toàn bộ router với tiền tố /api/v1
├── core/
│   ├── config.py                            # Đọc biến môi trường từ .env (pydantic-settings)
│   ├── database.py                          # Engine & Session SQLAlchemy 2 (không create_all)
│   ├── security.py                          # bcrypt.hashpw/checkpw, jwt.encode/decode
│   ├── deps.py                              # lay_nguoi_dung_hien_tai, yeu_cau_quan_tri
│   ├── response.py                          # Chuẩn hóa JSON {success, message, data}
│   └── chatbot_data.py                      # Từ điển từ khóa & cấu hình chatbot (Phúc - sẽ tạo khi code)
├── models/                                  # 16 bảng + 1 view khớp database/shop_cau_long.sql
│   ├── nguoi_dung.py                        # nguoi_dung, tai_khoan_lien_ket, dia_chi
│   ├── san_pham.py                          # danh_muc, thuong_hieu, san_pham, bien_the_san_pham, hinh_anh_san_pham
│   ├── khuyen_mai.py                        # khuyen_mai, khuyen_mai_san_pham
│   ├── gio_hang.py                          # gio_hang
│   ├── don_hang.py                          # don_hang, chi_tiet_don_hang, thanh_toan
│   ├── chatbot.py                           # phien_chat, tin_nhan_chat
│   └── views.py                             # v_gia_san_pham (VIEW chỉ đọc)
├── schemas/                                 # Request & Response cho 11 nhóm:
│   │                                        # tai_khoan (Vương); san_pham, danh_muc, thuong_hieu,
│   │                                        # khuyen_mai (Đạt); gio_hang, dia_chi, don_hang (Kim);
│   │                                        # thanh_toan, thong_ke (Vỹ); chatbot (Phúc)
├── repositories/                            # Truy vấn CSDL tương ứng 11 nhóm trên
├── services/                                # Nghiệp vụ 11 nhóm + mail_service.py (Vương),
│                                            # stripe_service.py (Vỹ), chatbot_service.py (Phúc)
└── routers/
    ├── health.py                            # GET /health, GET /health/db
    ├── auth.py, ho_so.py                    # Vương
    ├── san_pham.py, danh_muc.py, thuong_hieu.py # Đạt
    ├── gio_hang.py, dia_chi.py, don_hang.py # Kim
    ├── thanh_toan.py, stripe_webhook.py     # Vỹ
    ├── chatbot.py                           # Phúc
    └── admin/                               # Mọi router đều gắn Depends(yeu_cau_quan_tri)
        ├── khach_hang.py                    # Vương
        ├── san_pham.py, danh_muc.py, thuong_hieu.py, khuyen_mai.py # Đạt
        ├── don_hang.py                      # Kim
        └── thong_ke.py                      # Vỹ

frontend/src/
├── api/
│   ├── endpoints.js                         # Tập trung toàn bộ đường dẫn API
│   ├── axiosClient.js                       # Đọc VITE_API_URL, tự gắn Bearer token, bắt 401
│   ├── authApi.js                           # Vương
│   ├── sanPhamApi.js                        # Đạt
│   ├── gioHangApi.js, donHangApi.js         # Kim
│   ├── thanhToanApi.js                      # Vỹ
│   ├── chatApi.js                           # Phúc
│   └── adminApi.js                          # Dùng chung cho các trang quản trị
├── context/                                 # AuthContext.jsx (Vương), CartContext.jsx (Kim)
├── routes/                                  # AppRoutes.jsx, ProtectedRoute.jsx, AdminRoute.jsx
├── layouts/                                 # ClientLayout.jsx, AdminLayout.jsx
├── components/                              # ChatBox.jsx (Phúc), PageHeader.jsx
└── pages/
    ├── auth/                                # Login, Register, ForgotPassword (Vương)
    ├── client/                              # Home, Products, ProductDetail (Đạt);
    │                                        # Cart, Checkout, MyOrders (Kim); PaymentResult (Vỹ)
    └── admin/                               # Dashboard (Vỹ); Products, Categories, Brands,
                                             # Promotions (Đạt); Orders (Kim); Customers (Vương)
```

---

## 5. Quy chuẩn chung, gom đường dẫn và thư viện chính

### 5.1. Quy chuẩn chung
- **Xác thực API:** Dùng **JWT (`PyJWT`)**. Frontend tự động gửi header `Authorization: Bearer <token>` qua `axiosClient.js`.
- **Phân quyền:** Dependency `lay_nguoi_dung_hien_tai` kiểm tra đăng nhập (`401`) và trạng thái khóa tài khoản (`403`); dependency `yeu_cau_quan_tri` trong `app/core/deps.py` kiểm tra `vai_tro == 'quan_tri'` (`403`).
- **Định dạng phản hồi thống nhất:** Mọi API trả về `{ "success": true | false, "message": "...", "data": ... }` kèm đúng mã HTTP (`200`, `201`, `401`, `403`, `404`, `422`, `501`).
- **Quy ước đặt tên hàm trong repository/service:** `lay_danh_sach`, `lay_chi_tiet`, `tao`, `cap_nhat`, `xoa`.
- **Gom đường dẫn API:**
  - **Backend:** Tất cả router được gắn tập trung trong `app/main.py` với tiền tố `/api/v1` (đường dẫn tiếng Việt không dấu nối bằng `-`).
  - **Frontend:** Mọi đường dẫn API chỉ khai báo tại `frontend/src/api/endpoints.js`; các trang gọi qua `src/api/*Api.js`, không gọi `axios` trực tiếp.

### 5.2. Thư viện và hàm chính sử dụng ở Backend

| Nghiệp vụ | Thư viện | Hàm / cơ chế chính |
| :--- | :--- | :--- |
| Mật khẩu | `bcrypt` | `bcrypt.hashpw`, `bcrypt.checkpw` |
| Đăng nhập (JWT) | `PyJWT` | `jwt.encode`, `jwt.decode` |
| Đăng nhập Google, Facebook | `Authlib` | `authorize_redirect`, `authorize_access_token` |
| Gửi email (Mailtrap) | `fastapi-mail` | `FastMail.send_message` |
| Đặt hàng (tránh bán quá kho) | `SQLAlchemy 2` | Transaction của SQLAlchemy kèm `with_for_update()` khóa dòng tồn kho |
| Thanh toán Stripe | `stripe` | `stripe.checkout.Session.create`, `stripe.Webhook.construct_event` |

---

## 6. Cơ sở dữ liệu (`database/shop_cau_long.sql`)

Toàn bộ bảng được khởi tạo trực tiếp từ file `database/shop_cau_long.sql` (không dùng `create_all`, không dùng Alembic), gồm **16 bảng** và **1 view chỉ đọc**:
- **Tài khoản (3 bảng):** `nguoi_dung`, `tai_khoan_lien_ket`, `dia_chi`
- **Sản phẩm & Khuyến mãi (7 bảng):** `danh_muc`, `thuong_hieu`, `san_pham` (có cột `trinh_do`), `bien_the_san_pham`, `hinh_anh_san_pham`, `khuyen_mai`, `khuyen_mai_san_pham`
- **Giỏ hàng (1 bảng):** `gio_hang`
- **Đơn hàng & Thanh toán (3 bảng):** `don_hang`, `chi_tiet_don_hang`, `thanh_toan`
- **Chatbot (2 bảng):** `phien_chat`, `tin_nhan_chat`
- **View chỉ đọc (1 view):** `v_gia_san_pham` (tự tính giá bán sau khuyến mãi cho từng biến thể đang hoạt động)

---

## 7. Các luồng nghiệp vụ chính

- **Quên mật khẩu:** Tạo **JWT hết hạn ngắn**, chỉ dùng được **một lần** (ví dụ gắn dấu vân tay từ hash mật khẩu hiện tại để khi đổi mật khẩu xong token tự mất hiệu lực), gửi liên kết qua `FastMail.send_message`, **không thêm bảng mới** vào CSDL.
- **Chatbot:** Khách hỏi → backend chuẩn hóa câu hỏi bằng hàm Python bỏ dấu tiếng Việt (`unicodedata`, xử lý riêng chữ `đ`/`Đ`), đối chiếu từ khóa trong `app/core/chatbot_data.py` để tách điều kiện (loại sản phẩm, tầm giá, đang giảm giá) → truy vấn view `v_gia_san_pham` trên MySQL → trả danh sách sản phẩm thật và lưu lịch sử vào `phien_chat`, `tin_nhan_chat`. Không tìm thấy thì báo không có, không tự bịa.
- **Đặt hàng & Thanh toán:** Đặt hàng mở transaction SQLAlchemy + `with_for_update()` kiểm tra và trừ `ton_kho` → tạo đơn `cho_xu_ly` → nếu chọn Stripe thì gọi `stripe.checkout.Session.create` chuyển sang trang Stripe → Stripe gọi webhook về `/api/v1/stripe-webhook` → xác thực bằng `stripe.Webhook.construct_event` → cập nhật bảng `thanh_toan` → gửi mail xác nhận đơn hàng qua Mailtrap.
- **Gửi mail:** Dùng khi đăng ký tài khoản, quên mật khẩu và xác nhận đơn hàng.

---

## 8. Kế hoạch 3 tuần

| Tuần | Việc | Kết quả |
| :--- | :--- | :--- |
| 1 | CSDL, khung dự án, đăng nhập, sản phẩm | Đăng nhập và xem được sản phẩm |
| 2 | Giỏ hàng, đơn hàng, Stripe, mail, admin | Mua được hàng từ đầu đến cuối |
| 3 | Chatbot, kiểm thử, báo cáo (mốc 8/1/2027) | Sẵn sàng demo |

---

## 9. Để không lạc đề

Chưa làm: đánh giá sản phẩm, mã giảm giá (voucher), yêu thích, chat với nhân viên. Đề không yêu cầu các phần này.
