import { Link } from 'react-router-dom';
import PageHeader from '../../components/PageHeader';

export default function Home() {
  return (
    <div className="space-y-6">
      <PageHeader
        title="Trang chủ — Shop Cầu Lông"
        subtitle="Chào mừng đến với hệ thống cửa hàng cầu lông. Bạn có thể điều hướng các trang khung hoặc mở khung Chat tư vấn ở góc dưới bên phải."
      />
      <div className="flex flex-wrap gap-3 text-sm">
        <Link
          to="/san-pham"
          className="rounded-lg bg-emerald-600 px-4 py-2 font-medium text-white hover:bg-emerald-700"
        >
          Xem sản phẩm
        </Link>
        <Link
          to="/san-pham/vot-yonex-mau"
          className="rounded-lg border border-slate-300 bg-white px-4 py-2 hover:bg-slate-100"
        >
          Xem mẫu chi tiết sản phẩm
        </Link>
        <Link
          to="/gio-hang"
          className="rounded-lg border border-slate-300 bg-white px-4 py-2 hover:bg-slate-100"
        >
          Mở giỏ hàng
        </Link>
        <Link
          to="/ket-qua-thanh-toan"
          className="rounded-lg border border-slate-300 bg-white px-4 py-2 hover:bg-slate-100"
        >
          Xem trang kết quả thanh toán
        </Link>
      </div>
    </div>
  );
}
