from fastapi import FastAPI
from src.api import user_endpoint, product_endpoint

app = FastAPI(
    title="E-Ticaret Demo API",
    description="AI destekli geliştirme eğitimi demo projesi",
    version="0.1.0"
)

app.include_router(user_endpoint.router, prefix="/api/v1", tags=["users"])
app.include_router(product_endpoint.router, prefix="/api/v1", tags=["products"])


@app.get("/")
def root():
    return {"message": "E-Ticaret Demo API", "version": "0.1.0"}
