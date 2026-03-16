import { Router, Request, Response } from "express";
import db from "../database";

const router = Router();

// Urun listeleme
router.get("/products", (req: Request, res: Response) => {
  const { category, min_price, max_price, page = "1", limit = "20" } = req.query;

  let query = "SELECT * FROM products WHERE 1=1";
  const params: any[] = [];

  if (category) {
    query += " AND category = ?";
    params.push(category);
  }
  if (min_price) {
    query += " AND price >= ?";
    params.push(Number(min_price));
  }
  if (max_price) {
    query += " AND price <= ?";
    params.push(Number(max_price));
  }

  const offset = (Number(page) - 1) * Number(limit);
  query += " LIMIT ? OFFSET ?";
  params.push(Number(limit), offset);

  const result = db.prepare(query).all(...params);
  res.json(result);
});

// Urun olusturma
router.post("/products", (req: Request, res: Response) => {
  const { name, price, category, stock } = req.body;
  db.prepare(
    "INSERT INTO products (name, price, category, stock) VALUES (?, ?, ?, ?)"
  ).run(name, price, category, stock);
  res.json({ status: "created" });
});

// Urun detayi
router.get("/products/:productId", (req: Request, res: Response) => {
  const result = db.prepare(
    "SELECT * FROM products WHERE id = ?"
  ).get(req.params.productId);
  res.json(result);
});

// Urun silme
router.delete("/products/:productId", (req: Request, res: Response) => {
  db.prepare(
    "DELETE FROM products WHERE id = ?"
  ).run(req.params.productId);
  res.json({ status: "deleted" });
});

export { router as productRouter };
