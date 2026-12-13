import { Navigate, Route, Routes } from 'react-router-dom';
import AdminLayout from '../layouts/AdminLayout';
import ClientLayout from '../layouts/ClientLayout';
import AdminRoute from './AdminRoute';
import ProtectedRoute from './ProtectedRoute';

// Trang xác thực
import ForgotPassword from '../pages/auth/ForgotPassword';
import Login from '../pages/auth/Login';
import Register from '../pages/auth/Register';

// Trang khách hàng
import Cart from '../pages/client/Cart';
import Checkout from '../pages/client/Checkout';
import Home from '../pages/client/Home';
import MyOrders from '../pages/client/MyOrders';
import PaymentResult from '../pages/client/PaymentResult';
import ProductDetail from '../pages/client/ProductDetail';
import Products from '../pages/client/Products';

// Trang quản trị
import Brands from '../pages/admin/Brands';
import Categories from '../pages/admin/Categories';
import Customers from '../pages/admin/Customers';
import Dashboard from '../pages/admin/Dashboard';
import Orders from '../pages/admin/Orders';
import AdminProducts from '../pages/admin/Products';
import Promotions from '../pages/admin/Promotions';

export default function AppRoutes() {
  return (
    <Routes>
      {/* Khu vực khách hàng & xác thực */}
      <Route element={<ClientLayout />}>
        <Route path="/" element={<Home />} />
        <Route path="/san-pham" element={<Products />} />
        <Route path="/san-pham/:slug" element={<ProductDetail />} />
        <Route path="/gio-hang" element={<Cart />} />
        <Route path="/ket-qua-thanh-toan" element={<PaymentResult />} />

        {/* Xác thực */}
        <Route path="/dang-nhap" element={<Login />} />
        <Route path="/dang-ky" element={<Register />} />
        <Route path="/quen-mat-khau" element={<ForgotPassword />} />

        {/* Yêu cầu đăng nhập */}
        <Route element={<ProtectedRoute />}>
          <Route path="/thanh-toan" element={<Checkout />} />
          <Route path="/don-hang" element={<MyOrders />} />
        </Route>
      </Route>

      {/* Khu vực quản trị (bắt buộc quyền quan_tri) */}
      <Route element={<AdminRoute />}>
        <Route path="/quan-tri" element={<AdminLayout />}>
          <Route index element={<Dashboard />} />
          <Route path="san-pham" element={<AdminProducts />} />
          <Route path="danh-muc" element={<Categories />} />
          <Route path="thuong-hieu" element={<Brands />} />
          <Route path="khuyen-mai" element={<Promotions />} />
          <Route path="don-hang" element={<Orders />} />
          <Route path="khach-hang" element={<Customers />} />
        </Route>
      </Route>

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
