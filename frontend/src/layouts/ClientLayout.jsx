import { Link, Outlet } from 'react-router-dom';
import ChatBox from '../components/ChatBox';
import { useAuth } from '../context/AuthContext';
import { useCart } from '../context/CartContext';

/**
 * Bố cục chung cho khu vực khách hàng (Header, nội dung trang, Footer và ChatBox).
 */
export default function ClientLayout() {
  const { isAuthenticated, isAdmin, user, logout } = useAuth();
  const { tongSoLuong } = useCart();

  return (
    <div className="flex min-h-screen flex-col bg-slate-50">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-4 px-4 py-3">
          <Link to="/" className="text-lg font-bold text-emerald-700">
            Shop Cầu Lông
          </Link>

          <nav className="flex flex-wrap items-center gap-4 text-sm font-medium text-slate-700">
            <Link to="/" className="hover:text-emerald-600">
              Trang chủ
            </Link>
            <Link to="/san-pham" className="hover:text-emerald-600">
              Sản phẩm
            </Link>
            <Link to="/gio-hang" className="hover:text-emerald-600">
              Giỏ hàng ({tongSoLuong})
            </Link>
            <Link to="/don-hang" className="hover:text-emerald-600">
              Đơn hàng
            </Link>
            <Link to="/quan-tri" className="text-amber-700 hover:text-amber-800">
              Quản trị
            </Link>
          </nav>

          <div className="flex items-center gap-3 text-sm">
            {isAuthenticated ? (
              <>
                <span className="text-slate-600">
                  {user?.ten || 'Người dùng'} {isAdmin ? '(Admin)' : ''}
                </span>
                <button
                  type="button"
                  onClick={logout}
                  className="rounded-lg border border-slate-300 px-3 py-1 hover:bg-slate-100"
                >
                  Đăng xuất
                </button>
              </>
            ) : (
              <>
                <Link
                  to="/dang-nhap"
                  className="rounded-lg border border-slate-300 px-3 py-1 hover:bg-slate-100"
                >
                  Đăng nhập
                </Link>
                <Link
                  to="/dang-ky"
                  className="rounded-lg bg-emerald-600 px-3 py-1 text-white hover:bg-emerald-700"
                >
                  Đăng ký
                </Link>
              </>
            )}
          </div>
        </div>
      </header>

      <main className="mx-auto w-full max-w-6xl flex-1 px-4 py-6">
        <Outlet />
      </main>

      <footer className="border-t border-slate-200 bg-white py-4 text-center text-xs text-slate-500">
        Shop Cầu Lông — Khung dự án FastAPI + React + MySQL
      </footer>

      <ChatBox />
    </div>
  );
}
