# Review 01 — Khởi tạo khung dự án Shop Cầu Lông (FastAPI + React + MySQL)

- **Ngày thực hiện:** 14/12/2026
- **Phạm vi:** Dựng khung dự án hoàn chỉnh cho Backend (`FastAPI`) và Frontend (`Vite + React + TailwindCSS`), cài thư viện, cấu hình môi trường, kiểm tra chạy thực tế. Chưa viết logic nghiệp vụ.
- **Nguyên tắc tuân thủ:** Không xóa/ghi đè file cũ, không sửa `database/shop_cau_long.sql`, chỉ bổ sung mục hướng dẫn vào `README.md`.

---

## 1. Đã làm những gì

### 1.1. Backend (`backend/`)
- Tạo môi trường ảo `backend/.venv` (Python `3.13.11`), cài đặt 16 gói thư viện ổn định và ghi đúng phiên bản vào `backend/requirements.txt`.
- Tạo `backend/.env.example` chứa đầy đủ biến môi trường mẫu (`DATABASE_URL`, `JWT_*`, `FRONTEND_URL`, `GOOGLE_*`, `FACEBOOK_*`, `MAIL_*`, `STRIPE_*`). Server vẫn khởi động bình thường khi thiếu khóa bên thứ 3.
- Dựng tầng `app/core/`:
  - `config.py`: Đọc cấu hình từ `.env` qua `pydantic-settings`.
  - `database.py`: Kết nối SQLAlchemy 2 + `pymysql` (không dùng `create_all`, không dùng Alembic), kèm hàm `kiem_tra_ket_noi_db()`.
  - `security.py`: Băm/kiểm tra mật khẩu (`bcrypt`) và tạo/giải mã JWT (`PyJWT`).
  - `deps.py`: Khung dependency `lay_nguoi_dung_hien_tai` (kiểm tra Bearer JWT) và `yeu_cau_quan_tri` (kiểm tra `vai_tro == 'quan_tri'`).
  - `response.py`: Chuẩn hóa mọi phản hồi JSON theo cấu trúc `{ "success": true|false, "message": "...", "data": ... }`, xử lý toàn cục mã lỗi `401`, `403`, `404`, `422`, `500` và helper `chua_trien_khai()` trả mã `501`.
- Dựng đủ **16 model bảng** và **1 model view chỉ đọc** bằng SQLAlchemy 2 trong `app/models/`, ánh xạ chính xác tên bảng và cột trong `database/shop_cau_long.sql`:
  1. `NguoiDung` → bảng `nguoi_dung` (`app/models/nguoi_dung.py`)
  2. `TaiKhoanLienKet` → bảng `tai_khoan_lien_ket` (`app/models/nguoi_dung.py`)
  3. `DiaChi` → bảng `dia_chi` (`app/models/nguoi_dung.py`)
  4. `DanhMuc` → bảng `danh_muc` (`app/models/san_pham.py`)
  5. `ThuongHieu` → bảng `thuong_hieu` (`app/models/san_pham.py`)
  6. `SanPham` → bảng `san_pham` (`app/models/san_pham.py`)
  7. `BienTheSanPham` → bảng `bien_the_san_pham` (`app/models/san_pham.py`)
  8. `HinhAnhSanPham` → bảng `hinh_anh_san_pham` (`app/models/san_pham.py`)
  9. `KhuyenMai` → bảng `khuyen_mai` (`app/models/khuyen_mai.py`)
  10. `KhuyenMaiSanPham` → bảng `khuyen_mai_san_pham` (`app/models/khuyen_mai.py`)
  11. `GioHang` → bảng `gio_hang` (`app/models/gio_hang.py`)
  12. `DonHang` → bảng `don_hang` (`app/models/don_hang.py`)
  13. `ChiTietDonHang` → bảng `chi_tiet_don_hang` (`app/models/don_hang.py`)
  14. `ThanhToan` → bảng `thanh_toan` (`app/models/don_hang.py`)
  15. `PhienChat` → bảng `phien_chat` (`app/models/chatbot.py`)
  16. `TinNhanChat` → bảng `tin_nhan_chat` (`app/models/chatbot.py`)
  - **View chỉ đọc:** `VGiaSanPham` → view `v_gia_san_pham` (`app/models/views.py`, chỉ dùng `SELECT`).
- Dựng đầy đủ 4 lớp `routers -> services -> repositories -> models` và `schemas/` (tách `Request`/`Response`) cho 11 nhóm chức năng (`tai_khoan`, `san_pham`, `danh_muc`, `thuong_hieu`, `khuyen_mai`, `gio_hang`, `dia_chi`, `don_hang`, `thanh_toan`, `thong_ke`, `chatbot`), kèm `mail_service.py`, `stripe_service.py`, `chatbot_service.py`, thư mục `app/templates/email/` và ghi chú người phụ trách trong từng file.
- Gắn toàn bộ router tiền tố `/api/v1` với đường dẫn tiếng Việt không dấu nối bằng `-`, các API chưa triển khai trả `501`, mọi router trong `routers/admin/` đều gắn `Depends(yeu_cau_quan_tri)`.
- Tạo sẵn `GET /api/v1/health`, `GET /api/v1/health/db` và bộ kiểm thử nền tảng `backend/tests/test_health.py` (4 test case).

### 1.2. Frontend (`frontend/`)
- Khởi tạo dự án Vite + React (JavaScript) + TailwindCSS v4 (`@tailwindcss/vite`), tạo `frontend/.env.example`.
- Tạo `src/api/endpoints.js` tập trung toàn bộ đường dẫn API, `src/api/axiosClient.js` tự đọc `VITE_API_URL`, tự gắn Bearer token và xử lý lỗi `401`, cùng 7 file gọi API theo từng nhóm (`authApi.js`, `sanPhamApi.js`, `gioHangApi.js`, `donHangApi.js`, `thanhToanApi.js`, `chatApi.js`, `adminApi.js`).
- Tạo `AuthContext.jsx`, `CartContext.jsx`, các route bảo vệ (`ProtectedRoute.jsx`, `AdminRoute.jsx`, `AppRoutes.jsx`), 2 layout (`ClientLayout.jsx`, `AdminLayout.jsx`), `ChatBox.jsx` mở/đóng được và đủ 17 trang khung (`auth/`: 3 trang, `client/`: 7 trang, `admin/`: 7 trang) có thể điều hướng.

### 1.3. Cấu hình chung & Tài liệu
- Tạo `.gitignore` ở thư mục gốc bỏ qua `.env`, `.venv`, `node_modules`, `dist`, `__pycache__`, `.pytest_cache`.
- Bổ sung mục 10 vào cuối `README.md` hướng dẫn import SQL, cài đặt và chạy Backend (`:8000`) & Frontend (`:5173`) trên Windows.

---

## 2. Cây thư mục thực tế

```text
CONG_NGHE_MOI/
├── .gitignore
├── README.md
├── database/
│   └── shop_cau_long.sql
├── docs/
│   ├── Mô tả dự án web shop cầu lông.pdf
│   └── review-01-khoi-tao-du-an.md
├── backend/
│   ├── .env.example
│   ├── requirements.txt
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   ├── deps.py
│   │   │   ├── response.py
│   │   │   └── security.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── chatbot.py
│   │   │   ├── don_hang.py
│   │   │   ├── gio_hang.py
│   │   │   ├── khuyen_mai.py
│   │   │   ├── nguoi_dung.py
│   │   │   ├── san_pham.py
│   │   │   └── views.py
│   │   ├── repositories/
│   │   │   ├── __init__.py
│   │   │   ├── chatbot.py
│   │   │   ├── danh_muc.py
│   │   │   ├── dia_chi.py
│   │   │   ├── don_hang.py
│   │   │   ├── gio_hang.py
│   │   │   ├── khuyen_mai.py
│   │   │   ├── san_pham.py
│   │   │   ├── tai_khoan.py
│   │   │   ├── thanh_toan.py
│   │   │   ├── thong_ke.py
│   │   │   └── thuong_hieu.py
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py
│   │   │   ├── chatbot.py
│   │   │   ├── danh_muc.py
│   │   │   ├── dia_chi.py
│   │   │   ├── don_hang.py
│   │   │   ├── gio_hang.py
│   │   │   ├── health.py
│   │   │   ├── ho_so.py
│   │   │   ├── san_pham.py
│   │   │   ├── stripe_webhook.py
│   │   │   ├── thanh_toan.py
│   │   │   ├── thuong_hieu.py
│   │   │   └── admin/
│   │   │       ├── __init__.py
│   │   │       ├── danh_muc.py
│   │   │       ├── don_hang.py
│   │   │       ├── khach_hang.py
│   │   │       ├── khuyen_mai.py
│   │   │       ├── san_pham.py
│   │   │       ├── thong_ke.py
│   │   │       └── thuong_hieu.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── chatbot.py
│   │   │   ├── danh_muc.py
│   │   │   ├── dia_chi.py
│   │   │   ├── don_hang.py
│   │   │   ├── gio_hang.py
│   │   │   ├── khuyen_mai.py
│   │   │   ├── san_pham.py
│   │   │   ├── tai_khoan.py
│   │   │   ├── thanh_toan.py
│   │   │   ├── thong_ke.py
│   │   │   └── thuong_hieu.py
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── chatbot_service.py
│   │   │   ├── danh_muc.py
│   │   │   ├── dia_chi.py
│   │   │   ├── don_hang.py
│   │   │   ├── gio_hang.py
│   │   │   ├── khuyen_mai.py
│   │   │   ├── mail_service.py
│   │   │   ├── san_pham.py
│   │   │   ├── stripe_service.py
│   │   │   ├── tai_khoan.py
│   │   │   ├── thanh_toan.py
│   │   │   ├── thong_ke.py
│   │   │   └── thuong_hieu.py
│   │   └── templates/
│   │       └── email/
│   │           └── mau_co_ban.html
│   └── tests/
│       ├── __init__.py
│       └── test_health.py
└── frontend/
    ├── .env.example
    ├── index.html
    ├── package.json
    ├── package-lock.json
    ├── vite.config.js
    └── src/
        ├── index.css
        ├── main.jsx
        ├── api/
        │   ├── adminApi.js
        │   ├── authApi.js
        │   ├── axiosClient.js
        │   ├── chatApi.js
        │   ├── donHangApi.js
        │   ├── endpoints.js
        │   ├── gioHangApi.js
        │   ├── sanPhamApi.js
        │   └── thanhToanApi.js
        ├── components/
        │   ├── ChatBox.jsx
        │   └── PageHeader.jsx
        ├── context/
        │   ├── AuthContext.jsx
        │   └── CartContext.jsx
        ├── layouts/
        │   ├── AdminLayout.jsx
        │   └── ClientLayout.jsx
        ├── pages/
        │   ├── admin/
        │   │   ├── Brands.jsx
        │   │   ├── Categories.jsx
        │   │   ├── Customers.jsx
        │   │   ├── Dashboard.jsx
        │   │   ├── Orders.jsx
        │   │   ├── Products.jsx
        │   │   └── Promotions.jsx
        │   ├── auth/
        │   │   ├── ForgotPassword.jsx
        │   │   ├── Login.jsx
        │   │   └── Register.jsx
        │   └── client/
        │       ├── Cart.jsx
        │       ├── Checkout.jsx
        │       ├── Home.jsx
        │       ├── MyOrders.jsx
        │       ├── PaymentResult.jsx
        │       ├── ProductDetail.jsx
        │       └── Products.jsx
        └── routes/
            ├── AdminRoute.jsx
            ├── AppRoutes.jsx
            └── ProtectedRoute.jsx
```

---

## 3. Thư viện đã cài, phiên bản và công dụng

### 3.1. Backend (`backend/requirements.txt`, Python `3.13.11`)

| Thư viện | Phiên bản | Dùng để làm gì |
| :--- | :--- | :--- |
| `fastapi` | `0.168.0` | Framework xây dựng REST API nhanh, tự sinh Swagger UI |
| `uvicorn[standard]` | `0.56.0` | ASGI server chạy ứng dụng FastAPI (kèm watchfiles, websockets, httptools) |
| `sqlalchemy` | `2.1.10` | ORM ánh xạ 16 bảng và 1 view MySQL theo chuẩn SQLAlchemy 2 |
| `pymysql` | `1.2.4` | Driver Python kết nối tới cơ sở dữ liệu MySQL 8 |
| `cryptography` | `50.0.2` | Hỗ trợ xác thực `caching_sha2_password` của MySQL 8 và mã hóa OAuth/JWT |
| `pydantic-settings` | `2.16.4` | Đọc và kiểm tra cấu hình biến môi trường từ file `.env` |
| `pydantic[email]` | `2.14.4` | Validate dữ liệu Request/Response và định dạng email (`email-validator`) |
| `python-multipart` | `0.0.34` | Xử lý dữ liệu form và upload file ảnh sản phẩm |
| `pyjwt` | `2.15.1` | Tạo và xác thực JWT access token cho đăng nhập |
| `bcrypt` | `5.1.0` | Băm và kiểm tra mật khẩu an toàn |
| `authlib` | `1.9.11` | Tích hợp đăng nhập OAuth2 qua Google và Facebook |
| `httpx` | `0.29.0` | HTTP client bất đồng bộ (dùng cho OAuth2, gọi API ngoài và FastAPI `TestClient`) |
| `itsdangerous` | `2.2.0` | Ký session middleware cho luồng OAuth2 và token đặt lại mật khẩu |
| `fastapi-mail` | `1.6.8` | Gửi email xác thực, quên mật khẩu, xác nhận đơn hàng qua Mailtrap SMTP |
| `stripe` | `17.1.0` | Tích hợp Stripe Checkout (test mode) và xác thực Stripe Webhook |
| `pytest` | `9.2.0` | Chạy bộ kiểm thử tự động cho Backend |

### 3.2. Frontend (`frontend/package.json`, Node `v24.11.1` / npm `11.6.2`)

| Thư viện | Phiên bản | Dùng để làm gì |
| :--- | :--- | :--- |
| `react` / `react-dom` | `^19.3.1` | Thư viện xây dựng giao diện người dùng React |
| `react-router-dom` | `^7.18.7` | Điều hướng đa trang (Client, Auth, Admin) và route guard |
| `axios` | `^1.22.0` | Gọi REST API tới Backend qua `axiosClient.js` |
| `vite` | `^8.4.2` | Công cụ chạy dev server nhanh và đóng gói bản build Frontend |
| `@vitejs/plugin-react` | `^6.3.1` | Plugin hỗ trợ JSX và Fast Refresh cho React trên Vite |
| `tailwindcss` / `@tailwindcss/vite` | `^4.3.5` | Framework CSS tiện ích TailwindCSS v4 tích hợp trực tiếp với Vite |

---

## 4. Cách chạy dự án trên Windows

1. **Import CSDL:** Chạy file `database/shop_cau_long.sql` trong MySQL Workbench hoặc CLI (`mysql -u root -p < database/shop_cau_long.sql`).
2. **Chạy Backend (cổng `8000`):**
   ```powershell
   cd backend
   .\.venv\Scripts\Activate.ps1
   Copy-Item .env.example .env   # Sửa DATABASE_URL đúng mật khẩu MySQL máy bạn
   uvicorn app.main:app --reload --port 8000
   ```
3. **Chạy Frontend (cổng `5173`):**
   ```powershell
   cd frontend
   Copy-Item .env.example .env
   npm run dev
   ```
4. **Chạy test Backend:**
   ```powershell
   cd backend
   .\.venv\Scripts\pytest.exe -v
   ```

---

## 5. Kết quả kiểm tra thực tế (Mục 6)

| Hạng mục kiểm tra | Trạng thái | Kết quả thực tế ghi nhận |
| :--- | :--- | :--- |
| Cài thư viện Backend (`backend/.venv`) | **Đạt** | Cài đủ 16 gói vào `backend/.venv`, exit code `0`, không lỗi xung đột. |
| Nạp toàn bộ SQLAlchemy 2 models | **Đạt** | `Base.metadata.tables` nạp đủ **17** đối tượng (16 bảng + 1 view `v_gia_san_pham`), không lỗi mapper. |
| Khởi động `uvicorn app.main:app` | **Đạt** | Server khởi động thành công trên cổng `8000` dù chưa có `.env` và chưa điền khóa Google/Facebook/Mailtrap/Stripe. |
| `GET /api/v1/health` | **Đạt** | HTTP `200`, trả về `{"success": true, "message": "Hệ thống đang hoạt động bình thường.", "data": {"app": "Shop Cầu Lông API", "env": "development", "status": "ok"}}`. |
| `GET /api/v1/health/db` | **Chưa đạt (đúng dự kiến)** | HTTP `503`. Lỗi cụ thể: `(pymysql.err.OperationalError) (1045, "Access denied for user 'root'@'localhost' (using password: NO)")`. Lý do: chưa tạo file `backend/.env` chứa mật khẩu MySQL và chưa import `database/shop_cau_long.sql` (người dùng sẽ tự thực hiện). |
| Chạy `pytest -v` | **Đạt** | `4 passed, 1 warning in 5.28s` (`test_health_endpoint`, `test_not_found_format`, `test_admin_route_requires_auth`, `test_stub_endpoint_returns_501`). |
| Cài thư viện Frontend (`npm install`) | **Đạt** | Cài xong 73 packages, `0 vulnerabilities`. |
| Build Frontend (`npm run build`) | **Đạt** | `vite build` thành công trong `438ms` (`48 modules transformed`, xuất `dist/index.html`, CSS và JS). |
| Mở trang chủ Frontend (`:5173`) | **Đạt** | `GET http://127.0.0.1:5173/` trả HTTP `200` (593 bytes HTML kèm `@vite/client` và `@react-refresh`). |

---

## 6. Phần chưa làm, lỗi hoặc điểm cần lưu ý

- **Chưa triển khai nghiệp vụ:** Toàn bộ endpoint nghiệp vụ đang trả mã `501` theo đúng phạm vi bước khởi tạo khung; các trang Frontend mới là trang khung có điều hướng.
- **Kết nối MySQL (`/api/v1/health/db`):** Hiện trả `503` (lỗi 1045 do chưa có `backend/.env` và chưa import `database/shop_cau_long.sql`). Sau khi bạn import SQL và điền đúng `DATABASE_URL` vào `backend/.env`, gọi lại `GET /api/v1/health/db` để xác nhận HTTP `200`.
- **Cảnh báo nhỏ khi chạy `pytest`:** `StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated; install httpx2 instead` (xuất phát từ Starlette `1.10.0` mới phát hành, không làm hỏng test).
- **Ghi chú về `README.md`:** Các mục 1–9 ban đầu trong `README.md` vẫn giữ nguyên (mô tả phương án Laravel cũ theo đúng nguyên tắc không xóa/ghi đè); nhóm nên đọc **mục 10** ở cuối `README.md` để chạy đúng khung FastAPI + React hiện tại.
- **Lưu ý lệnh `mysql` trên Windows:** Service `MySQL80` đang chạy nhưng `mysql.exe` chưa có trong biến môi trường `PATH` của Windows; khi import SQL có thể dùng MySQL Workbench hoặc gọi đường dẫn đầy đủ tới `mysql.exe`.

---

## 7. Việc tiếp theo của từng thành viên

1. **Vương (Xác thực, Hồ sơ, Mailtrap, Quản trị khách hàng):**
   - Hoàn thiện `routers/auth.py`, `routers/ho_so.py`, `routers/admin/khach_hang.py` cùng `services/tai_khoan.py`, `services/mail_service.py`, `repositories/tai_khoan.py`, `schemas/tai_khoan.py`.
   - Implement đăng ký/đăng nhập `user/pass` (JWT), quên mật khẩu (gửi mail qua Mailtrap dùng template trong `app/templates/email/`), OAuth2 Google & Facebook (`authlib` + `SessionMiddleware`).
   - Hoàn thiện giao diện `Login.jsx`, `Register.jsx`, `ForgotPassword.jsx`, `admin/Customers.jsx` và nối `AuthContext` với `authApi.js`.

2. **Đạt (Sản phẩm, Danh mục, Thương hiệu, Khuyến mãi):**
   - Hoàn thiện `routers/san_pham.py`, `danh_muc.py`, `thuong_hieu.py` và các router `admin/san_pham.py`, `danh_muc.py`, `thuong_hieu.py`, `khuyen_mai.py` (kèm `schemas/`, `repositories/`, `services/` tương ứng).
   - Truy vấn giá hiển thị và bộ lọc khuyến mãi từ view chỉ đọc `v_gia_san_pham`.
   - Hoàn thiện giao diện `Products.jsx`, `ProductDetail.jsx` và 4 trang quản trị `admin/Products.jsx`, `Categories.jsx`, `Brands.jsx`, `Promotions.jsx`.

3. **Kim (Giỏ hàng, Địa chỉ, Đơn hàng):**
   - Hoàn thiện `routers/gio_hang.py`, `dia_chi.py`, `don_hang.py`, `routers/admin/don_hang.py` cùng tầng `schemas/`, `repositories/`, `services/`.
   - Xử lý kiểm tra tồn kho (`bien_the_san_pham.ton_kho`) khi đặt hàng và hoàn kho khi hủy đơn ở trạng thái `cho_xu_ly`.
   - Hoàn thiện `Cart.jsx`, `Checkout.jsx` (phần chọn địa chỉ & tạo đơn), `MyOrders.jsx`, `admin/Orders.jsx` và `CartContext.jsx`.

4. **Vỹ (Thanh toán Stripe & Thống kê quản trị):**
   - Hoàn thiện `routers/thanh_toan.py`, `stripe_webhook.py`, `routers/admin/thong_ke.py` cùng `services/stripe_service.py`, `thanh_toan.py`, `thong_ke.py` và `repositories/`.
   - Tạo Stripe Checkout Session (test mode, đơn vị `vnd`), xác thực chữ ký `Stripe-Signature` trong webhook để cập nhật bảng `thanh_toan` và gọi `MailService` gửi email xác nhận đơn.
   - Hoàn thiện `Checkout.jsx` (luồng chuyển hướng Stripe), `PaymentResult.jsx` và `admin/Dashboard.jsx`.

5. **Phúc (Chatbot tư vấn sản phẩm):**
   - Hoàn thiện `routers/chatbot.py`, `services/chatbot_service.py`, `repositories/chatbot.py`, `schemas/chatbot.py`.
   - Lưu phiên & lịch sử vào `phien_chat`, `tin_nhan_chat`; đọc sản phẩm thực tế (lọc theo loại, tầm giá, đang giảm giá, còn hàng) từ view `v_gia_san_pham`, tuyệt đối không tự bịa sản phẩm.
   - Nối `components/ChatBox.jsx` với `api/chatApi.js` để khách hàng hỏi đáp và bấm thẳng sang trang chi tiết sản phẩm.
