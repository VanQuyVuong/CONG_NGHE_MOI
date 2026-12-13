/**
 * Tập trung TẤT CẢ đường dẫn API của hệ thống.
 * Quy ước: Các trang và file *Api.js chỉ sử dụng hằng số từ đây, không tự ghép chuỗi URL rời rạc.
 */

export const ENDPOINTS = {
  // Hệ thống
  HEALTH: '/health',
  HEALTH_DB: '/health/db',

  // Xác thực & Hồ sơ (Vương)
  AUTH: {
    DANG_KY: '/xac-thuc/dang-ky',
    DANG_NHAP: '/xac-thuc/dang-nhap',
    QUEN_MAT_KHAU: '/xac-thuc/quen-mat-khau',
    DAT_LAI_MAT_KHAU: '/xac-thuc/dat-lai-mat-khau',
    GOOGLE: '/xac-thuc/google',
    FACEBOOK: '/xac-thuc/facebook',
  },
  HO_SO: {
    CHUNG: '/ho-so',
    DOI_MAT_KHAU: '/ho-so/doi-mat-khau',
  },

  // Sản phẩm, Danh mục, Thương hiệu (Đạt)
  SAN_PHAM: {
    DANH_SACH: '/san-pham',
    CHI_TIET: (slug) => `/san-pham/${slug}`,
  },
  DANH_MUC: {
    DANH_SACH: '/danh-muc',
  },
  THUONG_HIEU: {
    DANH_SACH: '/thuong-hieu',
  },

  // Giỏ hàng, Địa chỉ, Đơn hàng (Kim)
  GIO_HANG: {
    DANH_SACH: '/gio-hang',
    THEM: '/gio-hang/them',
    CHI_TIET: (id) => `/gio-hang/${id}`,
  },
  DIA_CHI: {
    DANH_SACH: '/dia-chi',
    CHI_TIET: (id) => `/dia-chi/${id}`,
  },
  DON_HANG: {
    DANH_SACH: '/don-hang',
    CHI_TIET: (id) => `/don-hang/${id}`,
    HUY: (id) => `/don-hang/${id}/huy`,
  },

  // Thanh toán (Vỹ)
  THANH_TOAN: {
    TAO_PHIEN_STRIPE: '/thanh-toan/tao-phien-stripe',
    TRANG_THAI: (donHangId) => `/thanh-toan/${donHangId}`,
  },

  // Chatbot (Phúc)
  CHATBOT: {
    HOI: '/chatbot/hoi',
    LICH_SU: (phienChatId) => `/chatbot/phien/${phienChatId}`,
  },

  // Quản trị (Admin)
  ADMIN: {
    KHACH_HANG: '/quan-tri/khach-hang',
    KHACH_HANG_TRANG_THAI: (id) => `/quan-tri/khach-hang/${id}/trang-thai`,
    SAN_PHAM: '/quan-tri/san-pham',
    SAN_PHAM_CHI_TIET: (id) => `/quan-tri/san-pham/${id}`,
    DANH_MUC: '/quan-tri/danh-muc',
    DANH_MUC_CHI_TIET: (id) => `/quan-tri/danh-muc/${id}`,
    THUONG_HIEU: '/quan-tri/thuong-hieu',
    THUONG_HIEU_CHI_TIET: (id) => `/quan-tri/thuong-hieu/${id}`,
    KHUYEN_MAI: '/quan-tri/khuyen-mai',
    KHUYEN_MAI_CHI_TIET: (id) => `/quan-tri/khuyen-mai/${id}`,
    DON_HANG: '/quan-tri/don-hang',
    DON_HANG_CHI_TIET: (id) => `/quan-tri/don-hang/${id}`,
    DON_HANG_TRANG_THAI: (id) => `/quan-tri/don-hang/${id}/trang-thai`,
    THONG_KE_TONG_QUAN: '/quan-tri/thong-ke/tong-quan',
    THONG_KE_DOANH_THU: '/quan-tri/thong-ke/doanh-thu-theo-thang',
  },
};
