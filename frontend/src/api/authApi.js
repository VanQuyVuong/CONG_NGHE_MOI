/**
 * API Xác thực và Hồ sơ người dùng (Người phụ trách: Vương)
 */
import axiosClient from './axiosClient';
import { ENDPOINTS } from './endpoints';

const authApi = {
  dangKy: (duLieu) => axiosClient.post(ENDPOINTS.AUTH.DANG_KY, duLieu),
  dangNhap: (duLieu) => axiosClient.post(ENDPOINTS.AUTH.DANG_NHAP, duLieu),
  quenMatKhau: (duLieu) => axiosClient.post(ENDPOINTS.AUTH.QUEN_MAT_KHAU, duLieu),
  datLaiMatKhau: (duLieu) => axiosClient.post(ENDPOINTS.AUTH.DAT_LAI_MAT_KHAU, duLieu),
  layHoSo: () => axiosClient.get(ENDPOINTS.HO_SO.CHUNG),
  capNhatHoSo: (duLieu) => axiosClient.put(ENDPOINTS.HO_SO.CHUNG, duLieu),
  doiMatKhau: (duLieu) => axiosClient.put(ENDPOINTS.HO_SO.DOI_MAT_KHAU, duLieu),
};

export default authApi;
