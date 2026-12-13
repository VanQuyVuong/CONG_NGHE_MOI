import { Link } from 'react-router-dom';
import PageHeader from '../../components/PageHeader';

export default function Register() {
  return (
    <div className="space-y-4">
      <PageHeader
        title="Đăng ký tài khoản"
        subtitle="Tạo tài khoản khách hàng mới và nhận email xác thực qua Mailtrap."
        owner="Vương"
      />
      <Link to="/dang-nhap" className="text-sm text-emerald-700 hover:underline">
        Đã có tài khoản? Quay lại đăng nhập
      </Link>
    </div>
  );
}
