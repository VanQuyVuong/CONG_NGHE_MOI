/**
 * API Giỏ hàng (Người phụ trách: Kim)
 */
import axiosClient from './axiosClient';
import { ENDPOINTS } from './endpoints';

const gioHangApi = {
  layGioHang: () => axiosClient.get(ENDPOINTS.GIO_HANG.DANH_SACH),
  themVaoGio: (duLieu) => axiosClient.post(ENDPOINTS.GIO_HANG.THEM, duLieu),
  capNhatSoLuong: (id, duLieu) => axiosClient.put(ENDPOINTS.GIO_HANG.CHI_TIET(id), duLieu),
  xoaKhoiGio: (id) => axiosClient.delete(ENDPOINTS.GIO_HANG.CHI_TIET(id)),
};

export default gioHangApi;
