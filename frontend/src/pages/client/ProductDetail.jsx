import { Link, useParams } from 'react-router-dom';
import PageHeader from '../../components/PageHeader';

export default function ProductDetail() {
  const { slug } = useParams();

  return (
    <div className="space-y-4">
      <PageHeader
        title={`Chi tiết sản phẩm: ${slug}`}
        subtitle="Hiển thị hình ảnh, mô tả, chọn biến thể (3U/4U, size giày...), giá khuyến mãi và nút thêm vào giỏ."
        owner="Đạt"
      />
      <Link to="/san-pham" className="text-sm text-emerald-700 hover:underline">
        ← Quay lại danh sách sản phẩm
      </Link>
    </div>
  );
}
