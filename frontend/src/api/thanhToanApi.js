/**
 * API Thanh toán Stripe / COD (Người phụ trách: Vỹ)
 */
import axiosClient from './axiosClient';
import { ENDPOINTS } from './endpoints';

const thanhToanApi = {
  taoPhienStripe: (duLieu) => axiosClient.post(ENDPOINTS.THANH_TOAN.TAO_PHIEN_STRIPE, duLieu),
  layTrangThai: (donHangId) => axiosClient.get(ENDPOINTS.THANH_TOAN.TRANG_THAI(donHangId)),
};

export default thanhToanApi;
