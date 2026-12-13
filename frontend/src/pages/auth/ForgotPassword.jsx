import { Link } from 'react-router-dom';
import PageHeader from '../../components/PageHeader';

export default function ForgotPassword() {
  return (
    <div className="space-y-4">
      <PageHeader
        title="Quên mật khẩu"
        subtitle="Gửi liên kết đặt lại mật khẩu về email qua Mailtrap."
        owner="Vương"
      />
      <Link to="/dang-nhap" className="text-sm text-emerald-700 hover:underline">
        ← Quay lại đăng nhập
      </Link>
    </div>
  );
}
