export interface User {
  id: number;
  name: string;
  email: string;
  password_hash: string;
  ssn: string | null;
  role: string;
  created_at: string;
}
