import { useState } from 'react';

/**
 * Khung ChatBox tư vấn sản phẩm cầu lông (có thể mở/đóng).
 * Người phụ trách hoàn thiện kết nối API chatbot: Phúc
 */
export default function ChatBox() {
  const [moKhung, setMoKhung] = useState(false);

  return (
    <div className="fixed right-5 bottom-5 z-50">
      {moKhung ? (
        <div className="flex h-96 w-80 flex-col overflow-hidden rounded-xl border border-slate-200 bg-white shadow-xl">
          <div className="flex items-center justify-between bg-emerald-600 px-4 py-3 text-white">
            <span className="font-semibold">Trợ lý Shop Cầu Lông</span>
            <button
              type="button"
              onClick={() => setMoKhung(false)}
              className="rounded px-2 py-0.5 text-sm hover:bg-emerald-700"
            >
              Đóng
            </button>
          </div>

          <div className="flex-1 space-y-2 overflow-y-auto p-3 text-sm text-slate-600">
            <div className="rounded-lg bg-slate-100 p-2.5">
              Xin chào! Bạn muốn tìm vợt, giày hay sản phẩm cầu lông đang giảm giá nào?
            </div>
          </div>

          <div className="border-t border-slate-200 p-2">
            <div className="flex gap-2">
              <input
                type="text"
                disabled
                placeholder="Nhập câu hỏi (sẽ kích hoạt khi nối API)..."
                className="flex-1 rounded-lg border border-slate-300 bg-slate-50 px-3 py-1.5 text-sm"
              />
              <button
                type="button"
                disabled
                className="rounded-lg bg-emerald-600 px-3 py-1.5 text-sm font-medium text-white opacity-60"
              >
                Gửi
              </button>
            </div>
          </div>
        </div>
      ) : (
        <button
          type="button"
          onClick={() => setMoKhung(true)}
          className="rounded-full bg-emerald-600 px-5 py-3 text-sm font-semibold text-white shadow-lg hover:bg-emerald-700"
        >
          Chat tư vấn
        </button>
      )}
    </div>
  );
}
