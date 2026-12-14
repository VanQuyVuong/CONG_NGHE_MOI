# 01. Mô tả chung dự án web shop cầu lông

Công nghệ: FastAPI (backend), React (frontend), MySQL. Báo cáo cuối kỳ: 8/1/2027.
Tài liệu liên quan: `02-backend.md`, `03-frontend.md`, `../database/shop_cau_long.sql`.
Phân công trong file này thay cho mọi ghi chú phân công cũ (kể cả ghi chú trong code khung).

## 1. Luật cho mọi thành viên và AI agent
1. Đọc đủ 3 file tài liệu và file SQL trước khi code.
2. Chỉ làm phần của người đang giao việc. Cần sửa phần người khác thì dừng lại và hỏi.
3. Không tự đổi tên bảng, cột, đường dẫn API, dạng JSON, trạng thái. Muốn đổi phải được Vương đồng ý và sửa tài liệu trước.
4. Tính năng làm thêm không được làm hỏng các luồng chính ở mục 4.
5. Không đưa mật khẩu, khóa bí mật vào code, Git hay khung chat.
6. Xong việc phải chạy thử thật, rồi tạo `docs/review-<số tiếp theo>-<nội dung>.md`. Không ghi "đã đạt" nếu chưa chạy.

## 2. Vai trò và trang
Khách chưa đăng nhập: xem sản phẩm và chat. Muốn mua phải đăng nhập.

| Người dùng | Trang | Chức năng | Người làm |
|---|---|---|---|
| Chung | Đăng nhập, Đăng ký | user/pass, Google, Facebook | Vương |
| Chung | Quên và đặt lại mật khẩu | Gửi link qua email | Vương |
| Khách | Hồ sơ | Xem, sửa thông tin | Vương |
| Khách | Trang chủ, Danh sách | Xem, tìm, lọc, phân trang | Kim |
| Khách | Chi tiết sản phẩm | Ảnh, biến thể, giá, tồn kho, thêm giỏ | Kim |
| Khách | Giỏ hàng | Sửa số lượng, xóa | Kim |
| Khách | Đặt hàng | Chọn hoặc thêm địa chỉ, ghi chú, tạo đơn | Kim |
| Khách | Đơn của tôi | Xem, hủy đơn chưa trả tiền, trả lại | Kim |
| Khách | Kết quả thanh toán | Hiện trạng thái thật của thanh toán | Vỹ |
| Khách | Khung chat | Hỏi sản phẩm, tư vấn | Phúc |
| Admin | Tổng quan | Doanh thu, số đơn, bán chạy | Vỹ |
| Admin | Sản phẩm | Thêm, sửa, ẩn, biến thể, ảnh, kho | Đạt |
| Admin | Danh mục, Thương hiệu | Thêm, sửa, xóa | Đạt |
| Admin | Khuyến mãi | Tạo đợt, chọn biến thể | Đạt |
| Admin | Đơn hàng | Xem, đổi trạng thái | Vỹ |
| Admin | Bán tại quầy | Chọn sản phẩm, thu tiền mặt, tạo đơn | Vỹ |
| Admin | Khách hàng | Xem, khóa, mở | Vương |

## 3. Phân công
| Người | Phụ trách | Phải xong trước để người khác dùng |
|---|---|---|
| Vương (trưởng nhóm) | Khung dự án, tài khoản, phân quyền, khách hàng | Đăng nhập, kiểm tra quyền |
| Đạt | Toàn bộ quản lý hàng hóa phía admin, dữ liệu mẫu | Sản phẩm mẫu |
| Kim | Toàn bộ đường mua hàng của khách đến lúc tạo đơn | Tạo đơn |
| Vỹ | Thanh toán, email đơn hàng, quản lý đơn, bán tại quầy, thống kê | Webhook |
| Phúc | Chatbot, giao diện khung chung, kiểm thử cả hệ thống, gộp báo cáo | Layout |

## 4. Luồng chính
### 4.1 Mua hàng và thanh toán
1. Khách thêm biến thể vào giỏ, chọn địa chỉ, bấm đặt hàng.
2. Backend kiểm tra tồn kho, tính giá từ `v_gia_san_pham`, tạo đơn `cho_xu_ly`, trừ kho, xóa giỏ. Tất cả trong một transaction.
3. Backend tạo dòng `thanh_toan` (`cho_xu_ly`) và phiên Stripe Checkout, trả link.
4. Khách trả tiền trên trang Stripe. Việc xác thực thẻ (OTP, 3D Secure) do Stripe làm.
5. Stripe gọi webhook. Backend kiểm tra chữ ký và số tiền, đặt thanh toán `da_thanh_toan`, đơn `da_xac_nhan`.
6. Backend gửi email xác nhận ngay. Gửi mail lỗi thì ghi log, không hủy kết quả thanh toán.
7. Trang kết quả hỏi backend trạng thái đơn rồi mới báo thành công.

Không bao giờ đánh dấu đã trả tiền chỉ vì trình duyệt quay về trang thành công.
Webhook gọi nhiều lần cũng chỉ cập nhật và gửi mail một lần.
Email đi vào hộp thư thử của Mailtrap, không đến hộp thư thật của khách. Không làm SMS vì đề không yêu cầu.

### 4.2 Trạng thái đơn
`cho_xu_ly` → `da_xac_nhan` → `dang_giao` → `hoan_thanh`
`cho_xu_ly` → `da_huy` (khách hủy, admin hủy, hoặc phiên Stripe hết hạn; phải hoàn kho một lần)
Admin không được giao đơn chưa thanh toán. Chưa làm hủy đơn đã trả tiền và hoàn tiền.

### 4.3 Chatbot
Câu hỏi → nhận ý định bằng từ khóa → truy vấn CSDL hoặc lấy câu soạn sẵn → trả lời kèm sản phẩm.
Bot không tự bịa tên hay giá.

### 4.4 Bán tại quầy
1. Khách đến tiệm chọn hàng. Admin tìm sản phẩm trên trang Bán tại quầy, nhập số lượng.
2. Khách trả tiền mặt, admin bấm xác nhận.
3. Trong một transaction: kiểm tra và trừ kho, tạo đơn `kenh_ban = tai_quay`, trạng thái `hoan_thanh`, thanh toán `tien_mat` và `da_thanh_toan`.

Khách không cần tài khoản (tên mặc định "Khách lẻ"). Không dùng Stripe, không gửi email. Giá lấy từ `v_gia_san_pham` như bán online.
Đơn tại quầy không đi qua các bước giao hàng và không hiện trong "Đơn của tôi".
Làm sau khi luồng mua online đã chạy ổn.

## 5. Kế hoạch
| Ngày | Mốc |
|---|---|
| 14/12 đến 16/12 | Khung chạy được trên máy cả nhóm, có dữ liệu mẫu |
| 17/12 đến 20/12 | Đăng nhập, quản lý sản phẩm, xem sản phẩm |
| 21/12 đến 27/12 | Giỏ, đơn, thanh toán, email |
| 28/12 đến 30/12 | Bán tại quầy |
| 28/12 đến 3/1 | Chatbot hoàn chỉnh, ghép, sửa lỗi |
| 4/1 đến 7/1 | Báo cáo PDF, tập demo |

## 6. Git
Nhánh chính `main`, nhánh ghép `develop`, mỗi việc một nhánh `feature/<ten-viec>`. Kéo `develop` mỗi ngày. Gộp qua merge request.
