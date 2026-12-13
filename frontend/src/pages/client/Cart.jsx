import { Link } from 'react-router-dom';
import PageHeader from '../../components/PageHeader';

export default function Cart() {
  return (
    <div className="space-y-4">
      <PageHeader
        title="Giỏ hàng"
        subtitle="Quản lý danh sách sản phẩm, chỉnh số lượng và chuyển sang đặt hàng."
        owner="Kim"
      />
      <Link
        to="/thanh-toan"
        className="inline-block rounded-lg bg-emerald-600 px-4 py-2 text-sm font-medium text-white hover:bg-emerald-700"
      >
        Tiến hành thanh toán
      </Link>
    </div>
  );
}
