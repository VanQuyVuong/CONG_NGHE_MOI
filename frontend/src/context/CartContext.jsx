import { createContext, useContext, useState } from 'react';

const CartContext = createContext(null);

/**
 * Context quản lý trạng thái giỏ hàng toàn ứng dụng.
 * Người phụ trách hoàn thiện nghiệp vụ giỏ hàng: Kim
 */
export function CartProvider({ children }) {
  const [items, setItems] = useState([]);

  const tongSoLuong = items.reduce((sum, item) => sum + (item.so_luong || 0), 0);

  const value = {
    items,
    setItems,
    tongSoLuong,
  };

  return <CartContext.Provider value={value}>{children}</CartContext.Provider>;
}

export function useCart() {
  const ctx = useContext(CartContext);
  if (!ctx) {
    throw new Error('useCart phải được dùng bên trong CartProvider');
  }
  return ctx;
}
