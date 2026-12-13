import { Link } from 'react-router-dom';
import PageHeader from '../../components/PageHeader';

export default function PaymentResult() {
  return (
    <div className="space-y-4">
      <PageHeader
        title="Kết quả thanh toán"
        subtitle="Hiển thị trạng thái sau khi quay về từ Stripe Checkout."
        owner="Vỹ"
      />
      <Link to="/don-hang" className="text-sm text-emerald-700 hover:underline">
        Xem đơn hàng của tôi →
      </Link>
    </div>
  );
}
