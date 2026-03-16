import express from "express";
import { userRouter } from "./routes/userRoutes";
import { productRouter } from "./routes/productRoutes";

const app = express();
app.use(express.json());

app.use("/api/v1", userRouter);
app.use("/api/v1", productRouter);

app.get("/", (req, res) => {
  res.json({ message: "E-Ticaret Demo API", version: "0.1.0" });
});

const PORT = process.env.PORT || 3000;

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});

export default app;
