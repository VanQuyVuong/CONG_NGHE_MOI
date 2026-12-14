-- CSDL shop cầu lông (MySQL 8.0+)
CREATE DATABASE IF NOT EXISTS shop_cau_long
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE shop_cau_long;

-- 1. Tài khoản
-- Người dùng (khách hàng và admin)
CREATE TABLE nguoi_dung (
  id         BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  ten       VARCHAR(100) NOT NULL,
  ten_dang_nhap   VARCHAR(50)  UNIQUE,
  email      VARCHAR(150) UNIQUE,            -- Facebook có thể không trả về email
  mat_khau   VARCHAR(255),                   -- đã hash; NULL nếu chỉ login Google/Facebook
  so_dien_thoai      VARCHAR(20),
  vai_tro       ENUM('khach_hang','quan_tri') NOT NULL DEFAULT 'khach_hang',
  dang_hoat_dong  BOOLEAN NOT NULL DEFAULT TRUE,  -- admin khóa/mở tài khoản
  ngay_xac_thuc_email DATETIME,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Liên kết đăng nhập Google/Facebook
CREATE TABLE tai_khoan_lien_ket (
  id               BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  nguoi_dung_id          BIGINT UNSIGNED NOT NULL,
  nha_cung_cap         ENUM('google','facebook') NOT NULL,
  ma_tai_khoan_lien_ket VARCHAR(191) NOT NULL,
  created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE (nha_cung_cap, ma_tai_khoan_lien_ket),
  FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung(id) ON DELETE CASCADE
);

-- Địa chỉ giao hàng
CREATE TABLE dia_chi (
  id             BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  nguoi_dung_id        BIGINT UNSIGNED NOT NULL,
  ten_nguoi_nhan  VARCHAR(100) NOT NULL,
  so_dien_thoai          VARCHAR(20)  NOT NULL,
  dia_chi_cu_the   VARCHAR(255) NOT NULL,
  phuong_xa           VARCHAR(100),
  tinh_thanh       VARCHAR(100) NOT NULL,
  mac_dinh     BOOLEAN NOT NULL DEFAULT FALSE,
  FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung(id) ON DELETE CASCADE
);

-- 2. Sản phẩm
-- Danh mục sản phẩm
CREATE TABLE danh_muc (
  id   BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  ten VARCHAR(100) NOT NULL,   -- Vợt, Giày, Quần áo, Cầu, Phụ kiện
  slug VARCHAR(120) NOT NULL UNIQUE
);

-- Hãng
CREATE TABLE thuong_hieu (
  id   BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  ten VARCHAR(100) NOT NULL UNIQUE   -- Yonex, Lining, Victor...
);

-- Sản phẩm
CREATE TABLE san_pham (
  id          BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  danh_muc_id BIGINT UNSIGNED NOT NULL,
  thuong_hieu_id    BIGINT UNSIGNED,
  ten        VARCHAR(200) NOT NULL,
  slug        VARCHAR(220) NOT NULL UNIQUE,
  mo_ta TEXT,
  trinh_do    ENUM('moi_choi','trung_binh','nang_cao'), -- chatbot tư vấn theo trình độ
  dang_hoat_dong   BOOLEAN NOT NULL DEFAULT TRUE,  -- ẩn thay vì xóa
  created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  FOREIGN KEY (danh_muc_id) REFERENCES danh_muc(id),
  FOREIGN KEY (thuong_hieu_id) REFERENCES thuong_hieu(id)
);

-- Mỗi sản phẩm có ít nhất 1 biến thể (vợt 4U-G5, giày size 42...)
CREATE TABLE bien_the_san_pham (
  id             BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  san_pham_id     BIGINT UNSIGNED NOT NULL,
  ma_sku            VARCHAR(50) NOT NULL UNIQUE,
  ten_bien_the   VARCHAR(100) NOT NULL,      -- '4U/G5', 'Size 42 - Trắng'
  gia          DECIMAL(12,0) NOT NULL,     -- VND
  ton_kho          INT UNSIGNED NOT NULL DEFAULT 0,
  dang_hoat_dong      BOOLEAN NOT NULL DEFAULT TRUE,
  INDEX (gia),
  FOREIGN KEY (san_pham_id) REFERENCES san_pham(id)
);

-- Ảnh sản phẩm
CREATE TABLE hinh_anh_san_pham (
  id         BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  san_pham_id BIGINT UNSIGNED NOT NULL,
  duong_dan        VARCHAR(500) NOT NULL,
  anh_chinh BOOLEAN NOT NULL DEFAULT FALSE,
  FOREIGN KEY (san_pham_id) REFERENCES san_pham(id) ON DELETE CASCADE
);

-- Khuyến mãi (mỗi dòng là 1 đợt giảm giá)
CREATE TABLE khuyen_mai (
  id             BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  ten           VARCHAR(150) NOT NULL,            -- 'Sale Tết 2027'
  kieu_giam  ENUM('phan_tram','so_tien') NOT NULL, -- giảm theo % hoặc số tiền
  gia_tri_giam DECIMAL(12,0) NOT NULL,
  ngay_bat_dau      DATETIME NOT NULL,
  ngay_ket_thuc        DATETIME NOT NULL,
  dang_hoat_dong      BOOLEAN NOT NULL DEFAULT TRUE,
  CHECK (ngay_ket_thuc > ngay_bat_dau),
  CHECK (gia_tri_giam > 0 AND (kieu_giam = 'so_tien' OR gia_tri_giam <= 100))
);

-- Đợt khuyến mãi áp dụng cho biến thể nào
CREATE TABLE khuyen_mai_san_pham (
  khuyen_mai_id BIGINT UNSIGNED NOT NULL,
  bien_the_id   BIGINT UNSIGNED NOT NULL,
  PRIMARY KEY (khuyen_mai_id, bien_the_id),
  FOREIGN KEY (khuyen_mai_id) REFERENCES khuyen_mai(id) ON DELETE CASCADE,
  FOREIGN KEY (bien_the_id) REFERENCES bien_the_san_pham(id) ON DELETE CASCADE
);

-- 3. Giỏ hàng
-- Giỏ hàng
CREATE TABLE gio_hang (
  id         BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  nguoi_dung_id    BIGINT UNSIGNED NOT NULL,
  bien_the_id BIGINT UNSIGNED NOT NULL,
  so_luong   INT UNSIGNED NOT NULL DEFAULT 1,
  CHECK (so_luong > 0),
  UNIQUE (nguoi_dung_id, bien_the_id),
  FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung(id) ON DELETE CASCADE,
  FOREIGN KEY (bien_the_id) REFERENCES bien_the_san_pham(id) ON DELETE CASCADE
);

-- 4. Đơn hàng và thanh toán
-- Đơn hàng
CREATE TABLE don_hang (
  id               BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  ma_don_hang       VARCHAR(30) NOT NULL UNIQUE,
  nguoi_dung_id          BIGINT UNSIGNED NOT NULL,  -- đơn tại quầy: admin tạo đơn
  kenh_ban         ENUM('online','tai_quay') NOT NULL DEFAULT 'online',
  ten_nguoi_nhan    VARCHAR(100) NOT NULL,   -- sao chép từ địa chỉ lúc đặt
  sdt_nguoi_nhan   VARCHAR(20)  NOT NULL,
  dia_chi_giao_hang VARCHAR(500) NOT NULL,
  tong_tien     DECIMAL(12,0) NOT NULL,
  ghi_chu             VARCHAR(500),              -- ghi chú của khách
  trang_thai           ENUM('cho_xu_ly','da_xac_nhan','dang_giao','hoan_thanh','da_huy')
                   NOT NULL DEFAULT 'cho_xu_ly',
  created_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at       TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung(id)
);

-- Chi tiết đơn hàng
CREATE TABLE chi_tiet_don_hang (
  id           BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  don_hang_id     BIGINT UNSIGNED NOT NULL,
  bien_the_id   BIGINT UNSIGNED NOT NULL,
  ten_san_pham VARCHAR(200) NOT NULL,      -- giữ nguyên dù sản phẩm đổi tên/giá
  ten_bien_the VARCHAR(100) NOT NULL,
  don_gia   DECIMAL(12,0) NOT NULL,
  so_luong     INT UNSIGNED NOT NULL,
  CHECK (so_luong > 0),
  FOREIGN KEY (don_hang_id) REFERENCES don_hang(id) ON DELETE CASCADE,
  FOREIGN KEY (bien_the_id) REFERENCES bien_the_san_pham(id)
);

-- Thanh toán
CREATE TABLE thanh_toan (
  id                       BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  don_hang_id                 BIGINT UNSIGNED NOT NULL,
  phuong_thuc                   ENUM('stripe','cod','tien_mat') NOT NULL DEFAULT 'stripe',
  stripe_session_id        VARCHAR(255) UNIQUE,
  stripe_payment_intent_id VARCHAR(255) UNIQUE,
  so_tien                   DECIMAL(12,0) NOT NULL,
  trang_thai                   ENUM('cho_xu_ly','da_thanh_toan','that_bai','da_hoan_tien') NOT NULL DEFAULT 'cho_xu_ly',
  ngay_thanh_toan                  DATETIME,
  created_at               TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (don_hang_id) REFERENCES don_hang(id)
);

-- 5. Chatbot
-- Cuộc trò chuyện với chatbot
CREATE TABLE phien_chat (
  id         BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  nguoi_dung_id    BIGINT UNSIGNED,               -- NULL nếu khách chưa đăng nhập
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung(id) ON DELETE CASCADE
);

-- Tin nhắn chatbot
CREATE TABLE tin_nhan_chat (
  id         BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  phien_chat_id BIGINT UNSIGNED NOT NULL,
  nguoi_gui     ENUM('khach','bot') NOT NULL,
  noi_dung    TEXT NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (phien_chat_id) REFERENCES phien_chat(id) ON DELETE CASCADE
);

-- VIEW (bảng ảo): tự tính giá đang bán của mọi sản phẩm.
-- Trang sản phẩm, giỏ hàng, chatbot đều đọc giá từ đây.
CREATE VIEW v_gia_san_pham AS
SELECT v.id AS bien_the_id, p.id AS san_pham_id, p.ten AS ten_san_pham,
       v.ten_bien_the, p.danh_muc_id, p.thuong_hieu_id, v.gia, v.ton_kho,
       COALESCE(MIN(CASE pr.kieu_giam
         WHEN 'phan_tram' THEN ROUND(v.gia * (100 - pr.gia_tri_giam) / 100)
         WHEN 'so_tien'  THEN GREATEST(CAST(v.gia AS SIGNED) - pr.gia_tri_giam, 0)
       END), v.gia) AS gia_ban,
       COUNT(pr.id) > 0 AS dang_giam_gia
FROM san_pham p
JOIN bien_the_san_pham v ON v.san_pham_id = p.id
LEFT JOIN khuyen_mai_san_pham pv ON pv.bien_the_id = v.id
LEFT JOIN khuyen_mai pr ON pr.id = pv.khuyen_mai_id
  AND pr.dang_hoat_dong AND NOW() BETWEEN pr.ngay_bat_dau AND pr.ngay_ket_thuc
WHERE p.dang_hoat_dong AND v.dang_hoat_dong
GROUP BY v.id, p.id, p.ten, v.ten_bien_the, p.danh_muc_id, p.thuong_hieu_id, v.gia, v.ton_kho;

-- Ví dụ: sản phẩm đang giảm giá, còn hàng, từ 500k đến 2 triệu
-- SELECT * FROM v_gia_san_pham
-- WHERE dang_giam_gia AND ton_kho > 0 AND gia_ban BETWEEN 500000 AND 2000000
-- ORDER BY gia_ban;
