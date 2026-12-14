# 03. Frontend (React + Vite + Tailwind)

Đọc `01-mo-ta-chung.md` và `02-backend.md` trước.

## 1. Thư mục trong src/
| Thư mục | Nội dung |
|---|---|
| api/ | endpoints.js, axiosClient.js, các file *Api.js |
| routes/ | AppRoutes, ProtectedRoute, AdminRoute |
| context/ | AuthContext (Vương), CartContext (Kim) |
| layouts/ | ClientLayout, AdminLayout (Phúc) |
| components/ | ChatBox (Phúc), component dùng chung |
| pages/ | auth, client, admin |

## 2. Quy tắc
- Đường dẫn API chỉ viết trong `api/endpoints.js`. Trang gọi hàm trong `*Api.js`, không gọi axios trực tiếp.
- Mỗi trang xử lý đủ 3 trạng thái: đang tải, trống, lỗi (hiện `message` của backend).
- Tiền hiển thị kiểu `1.250.000đ`, dùng chung một hàm.
- Ẩn nút ở frontend không thay cho kiểm tra quyền ở backend.
- Tên trường giữ đúng như backend: `ten`, `gia_ban`, `so_luong`.

## 3. Trang
| URL | File | Người | Cách hoạt động |
|---|---|---|---|
| /dang-nhap, /dang-ky | auth/Login, Register | Vương | Lưu token, về trang trước đó |
| /dang-nhap/mang-xa-hoi | auth/SocialCallback (tạo mới) | Vương | Đổi mã lấy token |
| /quen-mat-khau, /dat-lai-mat-khau | auth/ForgotPassword, ResetPassword (tạo mới) | Vương | Gửi email, đặt mật khẩu |
| /ho-so | client/Profile (tạo mới) | Vương | Sửa thông tin |
| /, /san-pham | client/Home, Products | Kim | Bộ lọc ghi lên URL, phân trang |
| /san-pham/:id | client/ProductDetail | Kim | Chọn biến thể rồi thêm giỏ; hết hàng thì khóa nút |
| /gio-hang | client/Cart | Kim | Sửa, xóa, tổng tiền |
| /thanh-toan | client/Checkout | Kim | Tạo đơn, gọi thanhToanApi (Vỹ), chuyển sang Stripe |
| /don-hang | client/MyOrders | Kim | Xem, hủy, nút trả tiền lại |
| /ket-qua-thanh-toan?don_hang_id= | client/PaymentResult | Vỹ | Hỏi lại đơn vài giây một lần, tối đa 30 giây; chưa xong thì báo đang xử lý |
| /admin | admin/Dashboard | Vỹ | Thống kê |
| /admin/san-pham, /admin/danh-muc, /admin/thuong-hieu, /admin/khuyen-mai | admin/Products, Categories, Brands, Promotions | Đạt | Bảng, form, xác nhận trước khi xóa |
| /admin/don-hang | admin/Orders | Vỹ | Lọc, đổi trạng thái |
| /admin/ban-tai-quay | admin/Pos (tạo mới) | Vỹ | Tìm sản phẩm, chọn biến thể, xem tổng tiền, xác nhận đã thu tiền; khóa nút khi đang gửi |
| /admin/khach-hang | admin/Customers | Vương | Khóa, mở |
| (mọi trang khách) | components/ChatBox | Phúc | Gửi câu hỏi, hiện thẻ sản phẩm bấm được |

## 4. endpoints.js
```js
const id = (base) => (x) => `${base}/${x}`;
export const EP = {
  // Vương
  DANG_KY: '/auth/dang-ky', DANG_NHAP: '/auth/dang-nhap', DANG_XUAT: '/auth/dang-xuat',
  DOI_MA: '/auth/doi-ma', QUEN_MK: '/auth/quen-mat-khau', DAT_LAI_MK: '/auth/dat-lai-mat-khau',
  SOCIAL: (p) => `/auth/${p}/redirect`, HO_SO: '/ho-so',
  AD_KHACH: '/admin/khach-hang', AD_KHACH_ID: id('/admin/khach-hang'),
  // Kim
  SAN_PHAM: '/san-pham', SAN_PHAM_ID: id('/san-pham'),
  DANH_MUC: '/danh-muc', THUONG_HIEU: '/thuong-hieu',
  GIO_HANG: '/gio-hang', GIO_HANG_ID: id('/gio-hang'),
  DIA_CHI: '/dia-chi', DIA_CHI_ID: id('/dia-chi'),
  DON_HANG: '/don-hang', DON_HANG_ID: id('/don-hang'), HUY_DON: (x) => `/don-hang/${x}/huy`,
  // Đạt
  AD_SAN_PHAM: '/admin/san-pham', AD_SAN_PHAM_ID: id('/admin/san-pham'),
  AD_THEM_BIEN_THE: (x) => `/admin/san-pham/${x}/bien-the`, AD_BIEN_THE_ID: id('/admin/bien-the'),
  AD_THEM_ANH: (x) => `/admin/san-pham/${x}/hinh-anh`, AD_ANH_ID: id('/admin/hinh-anh'),
  AD_DANH_MUC: '/admin/danh-muc', AD_DANH_MUC_ID: id('/admin/danh-muc'),
  AD_THUONG_HIEU: '/admin/thuong-hieu', AD_THUONG_HIEU_ID: id('/admin/thuong-hieu'),
  AD_KHUYEN_MAI: '/admin/khuyen-mai', AD_KHUYEN_MAI_ID: id('/admin/khuyen-mai'),
  // Vỹ
  THANH_TOAN: id('/thanh-toan'),
  AD_DON: '/admin/don-hang', AD_DON_ID: id('/admin/don-hang'),
  AD_TRANG_THAI: (x) => `/admin/don-hang/${x}/trang-thai`, AD_THONG_KE: '/admin/thong-ke',
  AD_BAN_QUAY: '/admin/ban-tai-quay',
  // Phúc
  CHAT: '/chatbot', CHAT_ID: id('/chatbot'),
};
```
