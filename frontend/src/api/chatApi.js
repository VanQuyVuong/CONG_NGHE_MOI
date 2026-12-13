/**
 * API Chatbot tư vấn sản phẩm (Người phụ trách: Phúc)
 */
import axiosClient from './axiosClient';
import { ENDPOINTS } from './endpoints';

const chatApi = {
  guiCauHoi: (duLieu) => axiosClient.post(ENDPOINTS.CHATBOT.HOI, duLieu),
  layLichSu: (phienChatId) => axiosClient.get(ENDPOINTS.CHATBOT.LICH_SU(phienChatId)),
};

export default chatApi;
