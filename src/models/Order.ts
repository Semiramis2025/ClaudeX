export interface Order {
  id: number;
  user_id: number;
  items: string; // JSON string
  subtotal: number;
  discount: number;
  tax: number;
  total: number;
  payment_id: string | null;
  status: string;
  cancel_reason: string | null;
  created_at: string;
}
