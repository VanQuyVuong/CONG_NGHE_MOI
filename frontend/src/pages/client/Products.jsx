import { Link } from 'react-router-dom';
import PageHeader from '../../components/PageHeader';

export default function Products() {
  return (
    <div className="space-y-4">
      <PageHeader
        title="Danh sách sản phẩm"
        subtitle="Xem, tìm kiếm, lọc sản phẩm theo danh mục, thương hiệu, tầm giá và khuyến mãi."
        owner="Đạt"
      />
      <Link
        to="/san-pham/vot-yonex-mau"
        className="inline-block text-sm text-emerald-700 hover:underline"
      >
        Đi tới trang chi tiết sản phẩm mẫu →
      </Link>
    </div>
  );
}
