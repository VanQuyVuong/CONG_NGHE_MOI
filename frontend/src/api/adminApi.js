/**
 * API Quản trị hệ thống (Admin): Vương, Đạt, Kim, Vỹ
 */
import axiosClient from './axiosClient';
import { ENDPOINTS } from './endpoints';

const adminApi = {
  // Khách hàng (Vương)
  layKhachHang: (params) => axiosClient.get(ENDPOINTS.ADMIN.KHACH_HANG, { params }),
  capNhatTrangThaiKhachHang: (id, duLieu) =>
    axiosClient.patch(ENDPOINTS.ADMIN.KHACH_HANG_TRANG_THAI(id), duLieu),

  // Sản phẩm, Danh mục, Thương hiệu, Khuyến mãi (Đạt)
  laySanPham: (params) => axiosClient.get(ENDPOINTS.ADMIN.SAN_PHAM, { params }),
  taoSanPham: (duLieu) => axiosClient.post(ENDPOINTS.ADMIN.SAN_PHAM, duLieu),
  capNhatSanPham: (id, duLieu) => axiosClient.put(ENDPOINTS.ADMIN.SAN_PHAM_CHI_TIET(id), duLieu),
  anSanPham: (id) => axiosClient.delete(ENDPOINTS.ADMIN.SAN_PHAM_CHI_TIET(id)),

  layDanhMuc: () => axiosClient.get(ENDPOINTS.ADMIN.DANH_MUC),
  taoDanhMuc: (duLieu) => axiosClient.post(ENDPOINTS.ADMIN.DANH_MUC, duLieu),
  capNhatDanhMuc: (id, duLieu) => axiosClient.put(ENDPOINTS.ADMIN.DANH_MUC_CHI_TIET(id), duLieu),
  xoaDanhMuc: (id) => axiosClient.delete(ENDPOINTS.ADMIN.DANH_MUC_CHI_TIET(id)),

  layThuongHieu: () => axiosClient.get(ENDPOINTS.ADMIN.THUONG_HIEU),
  taoThuongHieu: (duLieu) => axiosClient.post(ENDPOINTS.ADMIN.THUONG_HIEU, duLieu),
  capNhatThuongHieu: (id, duLieu) =>
    axiosClient.put(ENDPOINTS.ADMIN.THUONG_HIEU_CHI_TIET(id), duLieu),
  xoaThuongHieu: (id) => axiosClient.delete(ENDPOINTS.ADMIN.THUONG_HIEU_CHI_TIET(id)),

  layKhuyenMai: () => axiosClient.get(ENDPOINTS.ADMIN.KHUYEN_MAI),
  taoKhuyenMai: (duLieu) => axiosClient.post(ENDPOINTS.ADMIN.KHUYEN_MAI, duLieu),
  capNhatKhuyenMai: (id, duLieu) =>
    axiosClient.put(ENDPOINTS.ADMIN.KHUYEN_MAI_CHI_TIET(id), duLieu),
  xoaKhuyenMai: (id) => axiosClient.delete(ENDPOINTS.ADMIN.KHUYEN_MAI_CHI_TIET(id)),

  // Đơn hàng (Kim)
  layDonHang: (params) => axiosClient.get(ENDPOINTS.ADMIN.DON_HANG, { params }),
  layChiTietDonHang: (id) => axiosClient.get(ENDPOINTS.ADMIN.DON_HANG_CHI_TIET(id)),
  capNhatTrangThaiDonHang: (id, duLieu) =>
    axiosClient.patch(ENDPOINTS.ADMIN.DON_HANG_TRANG_THAI(id), duLieu),

  // Thống kê (Vỹ)
  layThongKeTongQuan: () => axiosClient.get(ENDPOINTS.ADMIN.THONG_KE_TONG_QUAN),
  layDoanhThuTheoThang: (params) =>
    axiosClient.get(ENDPOINTS.ADMIN.THONG_KE_DOANH_THU, { params }),
};

export default adminApi;
