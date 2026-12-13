/**
 * Component tiêu đề dùng chung cho các trang khung.
 */
export default function PageHeader({ title, subtitle, owner }) {
  return (
    <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-xs">
      <h1 className="text-2xl font-bold text-slate-900">{title}</h1>
      {subtitle && <p className="mt-2 text-sm text-slate-600">{subtitle}</p>}
      {owner && (
        <p className="mt-3 inline-block rounded-full bg-slate-100 px-3 py-1 text-xs font-medium text-slate-700">
          Phụ trách: {owner}
        </p>
      )}
    </div>
  );
}
