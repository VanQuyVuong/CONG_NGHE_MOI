import { Link, Outlet } from 'react-router-dom';

/**
 * Bố cục chung cho khu vực Quản trị (Sidebar điều hướng và vùng nội dung).
 */
const MENU_ADMIN = [
  { to: '/quan-tri', label: 'Tổng quan (Dashboard)' },
  { to: '/quan-tri/san-pham', label: 'Sản phẩm' },
  { to: '/quan-tri/danh-muc', label: 'Danh mục' },
  { to: '/quan-tri/thuong-hieu', label: 'Thương hiệu' },
  { to: '/quan-tri/khuyen-mai', label: 'Khuyến mãi' },
  { to: '/quan-tri/don-hang', label: 'Đơn hàng' },
  { to: '/quan-tri/khach-hang', label: 'Khách hàng' },
];

export default function AdminLayout() {
  return (
    <div className="flex min-h-screen bg-slate-100">
      <aside className="w-60 border-r border-slate-200 bg-slate-900 p-4 text-slate-100">
        <div className="mb-6 text-lg font-bold text-emerald-400">Quản trị Shop</div>
        <nav className="space-y-1 text-sm">
          {MENU_ADMIN.map((item) => (
            <Link
              key={item.to}
              to={item.to}
              className="block rounded-lg px-3 py-2 text-slate-200 hover:bg-slate-800"
            >
              {item.label}
            </Link>
          ))}
        </nav>

        <div className="mt-8 border-t border-slate-700 pt-4">
          <Link to="/" className="text-xs text-slate-400 hover:text-white">
            ← Về trang khách hàng
          </Link>
        </div>
      </aside>

      <main className="flex-1 p-6">
        <Outlet />
      </main>
    </div>
  );
}
