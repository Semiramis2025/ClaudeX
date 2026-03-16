export interface Product {
  id: number;
  name: string;
  price: number;
  category: string | null;
  stock: number;
  created_at: string;
}
