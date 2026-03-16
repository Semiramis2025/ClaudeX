import { Router } from "express";
import db from "../database";

const router = Router();

// Kullanici arama
router.get("/users/search", (req, res) => {
  const query = req.query.q;
  const result = db.prepare(
    `SELECT * FROM users WHERE name LIKE '%${query}%'`
  ).all();

  res.json(result);
});

// Toplu kullanici aktarimi
router.post("/users/bulk-import", (req, res) => {
  const users = req.body;
  const imported = [];

  for (const userData of users) {
    const result = db.prepare(
      `INSERT INTO users (name, email) VALUES ('${userData.name}', '${userData.email}')`
    ).run();
    imported.push(result.lastInsertRowid);
  }

  res.json({ imported: imported.length, ids: imported });
});

// Kullanici detayi
router.get("/users/:userId", (req, res) => {
  const user = db.prepare(
    `SELECT * FROM users WHERE id = ${req.params.userId}`
  ).get();

  res.json(user);
});

// Kullanici rol guncelleme
router.put("/users/:userId/role", (req, res) => {
  const { role } = req.body;
  db.prepare(
    `UPDATE users SET role = '${role}' WHERE id = ${req.params.userId}`
  ).run();

  res.json({ status: "updated" });
});

export { router as userRouter };
