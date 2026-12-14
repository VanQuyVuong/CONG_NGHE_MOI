# Web shop cầu lông

Đồ án nhóm: bán đồ cầu lông online và ghi đơn bán tại quầy.
FastAPI (backend), React + Vite (frontend), MySQL 8. Đăng nhập user/pass, Google, Facebook; Mailtrap; Stripe (test mode); chatbot.

## Nhóm
Vương (trưởng nhóm), Đạt, Kim, Phúc, Vỹ.

## Cấu trúc
- `backend/`: API
- `frontend/`: giao diện
- `database/shop_cau_long.sql`: cấu trúc CSDL
- `docs/`: mô tả chung (01), backend (02), frontend (03), các file review

## Cài đặt trên Windows
Cần Python 3.11+, Node.js LTS, MySQL 8.

1. CSDL: mở `database/shop_cau_long.sql` bằng MySQL Workbench và chạy (lần cài đầu).
2. Backend:
   ```powershell
   cd backend
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   copy .env.example .env
   uvicorn app.main:app --reload --port 8000
   ```
   Điền thông tin MySQL và các khóa vào `.env`. Tài liệu API: http://localhost:8000/docs
3. Frontend (mở cửa sổ khác):
   ```powershell
   cd frontend
   npm install
   copy .env.example .env
   npm run dev
   ```
   Mở http://localhost:5173

## Quy định
- Đọc `docs/01-mo-ta-chung.md` trước khi code.
- Không đưa file `.env` lên Git.
- Mỗi việc một nhánh `feature/<ten-viec>`, gộp vào `develop`.
