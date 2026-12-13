/**
 * API Địa chỉ giao hàng và Đơn hàng phía khách hàng (Người phụ trách: Kim)
 */
import axiosClient from './axiosClient';
import { ENDPOINTS } from './endpoints';

const donHangApi = {
  layDiaChi: () => axiosClient.get(ENDPOINTS.DIA_CHI.DANH_SACH),
  themDiaChi: (duLieu) => axiosClient.post(ENDPOINTS.DIA_CHI.DANH_SACH, duLieu),
  capNhatDiaChi: (id, duLieu) => axiosClient.put(ENDPOINTS.DIA_CHI.CHI_TIET(id), duLieu),
  xoaDiaChi: (id) => axiosClient.delete(ENDPOINTS.DIA_CHI.CHI_TIET(id)),
  layDanhSachDon: (params) => axiosClient.get(ENDPOINTS.DON_HANG.DANH_SACH, { params }),
  taoDonHang: (duLieu) => axiosClient.post(ENDPOINTS.DON_HANG.DANH_SACH, duLieu),
  layChiTietDon: (id) => axiosClient.get(ENDPOINTS.DON_HANG.CHI_TIET(id)),
  huyDonHang: (id) => axiosClient.post(ENDPOINTS.DON_HANG.HUY(id)),
};

export default donHangApi;
