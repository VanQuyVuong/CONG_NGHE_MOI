/**
 * API Sản phẩm, Danh mục, Thương hiệu phía khách hàng (Người phụ trách: Đạt)
 */
import axiosClient from './axiosClient';
import { ENDPOINTS } from './endpoints';

const sanPhamApi = {
  layDanhSach: (params) => axiosClient.get(ENDPOINTS.SAN_PHAM.DANH_SACH, { params }),
  layChiTiet: (slug) => axiosClient.get(ENDPOINTS.SAN_PHAM.CHI_TIET(slug)),
  layDanhMuc: () => axiosClient.get(ENDPOINTS.DANH_MUC.DANH_SACH),
  layThuongHieu: () => axiosClient.get(ENDPOINTS.THUONG_HIEU.DANH_SACH),
};

export default sanPhamApi;
