# 02. Backend (FastAPI)

Đọc `01-mo-ta-chung.md` trước. Cấu trúc bảng lấy theo `../database/shop_cau_long.sql`.
Nếu tên file trong khung thực tế khác tài liệu này, hỏi lại trước khi tạo file mới.

## 1. Phân lớp
`routers` (nhận yêu cầu) → `services` (nghiệp vụ) → `repositories` (truy vấn) → `models`.
`schemas` kiểm tra dữ liệu vào, ra. `core` chứa cấu hình, bảo mật, phân quyền, dạng trả về.
Router không viết truy vấn. Repository không tự commit, service quyết định commit.

## 2. File theo người
| Người | routers | services và phần khác |
|---|---|---|
| Vương | auth, ho_so, admin/khach_hang | tai_khoan, core/security, core/deps, models |
| Đạt | admin/san_pham, admin/danh_muc, admin/thuong_hieu, admin/khuyen_mai | san_pham (phần quản lý), danh_muc, thuong_hieu, khuyen_mai, dữ liệu mẫu |
| Kim | san_pham, danh_muc, thuong_hieu, gio_hang, dia_chi, don_hang | san_pham (phần xem), gio_hang, dia_chi, don_hang |
| Vỹ | thanh_toan, stripe_webhook, admin/don_hang, admin/ban_tai_quay, admin/thong_ke | stripe_service, mail_service (mail đơn), ban_tai_quay, thong_ke |
| Phúc | chatbot | chatbot_service, chatbot_repository, core/chatbot_data |

`san_pham` dùng chung: Đạt viết hàm quản lý, Kim viết hàm xem. Tách rõ hai nhóm hàm.
`mail_service` dùng chung: Vương viết hàm gửi cơ bản và mail mật khẩu.

## 3. Quy chuẩn
- Tiền tố `/api/v1`. Đường dẫn khai báo trong router, router gắn tại `app/main.py`.
- Tên hàm: `lay_danh_sach`, `lay_chi_tiet`, `tao`, `cap_nhat`, `xoa`.
- Trả về: `{"success": true, "message": "OK", "data": ...}`. Lỗi: `success=false`.
- Danh sách: `data = {"items": [], "total": 0, "page": 1, "limit": 12}`.
- Mã lỗi: 400 sai nghiệp vụ (hết hàng...), 401, 403, 404, 422.
- Đăng nhập: `Authorization: Bearer <JWT>`.
- Lấy `nguoi_dung_id` từ token, không nhận từ frontend. Giỏ, địa chỉ, đơn, phiên chat của người khác thì trả 404.
- Giá và tổng tiền do backend tính, không tin số frontend gửi lên.
- Mọi router `admin/` phải kiểm tra vai trò `quan_tri`.

## 4. API
### Vương
| API | Vào → ra |
|---|---|
| POST `/auth/dang-ky` | ten, ten_dang_nhap, email, mat_khau → token, người dùng |
| POST `/auth/dang-nhap` | ten_dang_nhap (hoặc email), mat_khau → access_token, người dùng |
| POST `/auth/dang-xuat` | frontend xóa token |
| GET `/auth/{provider}/redirect`, `/auth/{provider}/callback` | chuyển về frontend kèm mã sống 60 giây |
| POST `/auth/doi-ma` | ma → access_token |
| POST `/auth/quen-mat-khau`, `/auth/dat-lai-mat-khau` | email; token + mat_khau |
| GET, PUT `/ho-so` | ten, so_dien_thoai, email |
| GET `/admin/khach-hang`, PUT `/admin/khach-hang/{id}` | dang_hoat_dong |

Mật khẩu băm bằng bcrypt. Token đặt lại mật khẩu là JWT ngắn hạn, hết dùng được sau khi mật khẩu đổi. Tài khoản bị khóa không đăng nhập và không gọi API được.

### Đạt
| API | Ghi chú |
|---|---|
| GET, POST `/admin/san-pham`; GET, PUT, DELETE `/admin/san-pham/{id}` | DELETE là ẩn (`dang_hoat_dong = false`) |
| POST `/admin/san-pham/{id}/bien-the`; PUT, DELETE `/admin/bien-the/{id}` | gia > 0, ton_kho >= 0; DELETE là ẩn |
| POST `/admin/san-pham/{id}/hinh-anh`; DELETE `/admin/hinh-anh/{id}` | upload jpg, png, webp; giới hạn 2 MB |
| CRUD `/admin/danh-muc`, `/admin/thuong-hieu` | đang có sản phẩm thì không cho xóa |
| CRUD `/admin/khuyen-mai` | kèm `bien_the_ids`; chặn giảm số tiền >= giá |

### Kim
| API | Vào → ra |
|---|---|
| GET `/san-pham` | q, danh_muc_id, thuong_hieu_id, gia_tu, gia_den, giam_gia, page, limit → items gồm id, ten, anh, gia, gia_ban, dang_giam_gia |
| GET `/san-pham/{id}` | thông tin, hình ảnh, biến thể (bien_the_id, gia, gia_ban, ton_kho) |
| GET `/danh-muc`, `/thuong-hieu` | danh sách |
| GET, POST `/gio-hang`; PUT, DELETE `/gio-hang/{id}` | bien_the_id, so_luong; không vượt tồn kho |
| GET, POST `/dia-chi`; PUT, DELETE `/dia-chi/{id}` | chỉ một địa chỉ mặc định |
| POST `/don-hang` | dia_chi_id, ghi_chu → don_hang_id, ma_don_hang, tong_tien |
| GET `/don-hang`, `/don-hang/{id}` | kèm trang_thai_thanh_toan |
| PUT `/don-hang/{id}/huy` | chỉ khi `cho_xu_ly` |

### Vỹ
| API | Ghi chú |
|---|---|
| POST `/thanh-toan/{don_hang_id}` | trả `{"url": ...}`; đơn đã trả thì 400; phiên còn mở thì trả lại link cũ |
| POST `/stripe/webhook` | xử lý `checkout.session.completed`, `checkout.session.expired` |
| GET `/admin/don-hang`, `/admin/don-hang/{id}` | lọc theo trang_thai |
| PUT `/admin/don-hang/{id}/trang-thai` | chỉ theo đúng thứ tự ở file 01 mục 4.2 |
| POST `/admin/ban-tai-quay` | vào: items [{bien_the_id, so_luong}], ten_khach, so_dien_thoai, ghi_chu (3 trường sau không bắt buộc) → don_hang_id, ma_don_hang, tong_tien |
| GET `/admin/thong-ke` | doanh thu chỉ tính đơn đã thanh toán, tách theo `kenh_ban` |

Đơn tại quầy: `nguoi_dung_id` là admin đang đăng nhập, `ten_nguoi_nhan` mặc định "Khách lẻ", `dia_chi_giao_hang` là "Tại cửa hàng", không có số điện thoại thì để chuỗi rỗng.
`/admin/don-hang` lọc được theo `kenh_ban`. `/don-hang` của khách chỉ trả đơn `online`.

Stripe: currency `vnd`, số tiền là số nguyên đồng, `metadata` chứa `don_hang_id`, đặt `expires_at` khoảng 31 phút.
Thử webhook trên máy bằng Stripe CLI: `stripe listen --forward-to localhost:8000/api/v1/stripe/webhook`.

### Phúc
| API | Vào → ra |
|---|---|
| POST `/chatbot` | cau_hoi, phien_id (tùy chọn) → phien_id, tra_loi, san_pham[] |
| GET `/chatbot/{phien_id}` | lịch sử, chỉ chủ phiên đã đăng nhập |

Ý định: giảm giá; tầm giá ("dưới 1 triệu", "từ 500k đến 2tr"); danh mục, hãng; người mới (`trinh_do = moi_choi`); bảo quản; không hiểu. Hiểu cả chữ không dấu. Chỉ gợi ý hàng còn tồn kho.

## 5. Điểm nối giữa các người (thống nhất tên hàm)
| Hàm trong don_hang_service | Kim viết, ai gọi |
|---|---|
| `tao_don(db, nguoi_dung_id, dia_chi_id, ghi_chu)` | router đơn hàng |
| `huy_don(db, don_hang_id)`: đổi `da_huy`, hoàn kho một lần, đóng phiên Stripe còn mở | Kim, Vỹ (hết hạn, admin hủy) |
| `xac_nhan_da_thanh_toan(db, don_hang_id)`: đổi `da_xac_nhan` | Vỹ trong webhook |

Khóa dòng bằng `with_for_update()` khi trừ kho và khi đổi trạng thái đơn.

## 6. Kiểm thử tối thiểu
Bán tại quầy quá tồn kho bị từ chối và không trừ kho dở dang; khách không gọi được API bán tại quầy.
Khách gọi API admin bị 403; đặt quá tồn kho bị từ chối; khuyến mãi hết hạn trả giá gốc; hủy đơn hai lần chỉ hoàn kho một lần; webhook gửi lại không gửi thêm mail; chữ ký webhook sai bị từ chối.
