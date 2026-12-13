import { Link } from 'react-router-dom';
import PageHeader from '../../components/PageHeader';

export default function Login() {
  return (
    <div className="space-y-4">
      <PageHeader
        title="Đăng nhập"
        subtitle="Hỗ trợ đăng nhập tài khoản/mật khẩu, Google và Facebook."
        owner="Vương"
      />
      <div className="flex gap-4 text-sm">
        <Link to="/dang-ky" className="text-emerald-700 hover:underline">
          Chưa có tài khoản? Đăng ký
        </Link>
        <Link to="/quen-mat-khau" className="text-slate-600 hover:underline">
          Quên mật khẩu?
        </Link>
      </div>
    </div>
  );
}
