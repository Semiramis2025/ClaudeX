from fastapi import APIRouter, Depends, Query
from sqlalchemy import text

router = APIRouter()


def get_db():
    pass


@router.get("/products")
def list_products(
    category: str = None,
    min_price: float = None,
    max_price: float = None,
    page: int = 1,
    limit: int = 20,
    db=Depends(get_db)
):
    query = "SELECT * FROM products WHERE 1=1"
    params = {}

    if category:
        query += " AND category = :category"
        params["category"] = category
    if min_price is not None:
        query += " AND price >= :min_price"
        params["min_price"] = min_price
    if max_price is not None:
        query += " AND price <= :max_price"
        params["max_price"] = max_price

    offset = (page - 1) * limit
    query += f" LIMIT {limit} OFFSET {offset}"

    result = db.execute(text(query), params)
    return [dict(row._mapping) for row in result]


@router.post("/products")
def create_product(product: dict, db=Depends(get_db)):
    db.execute(
        text("""INSERT INTO products (name, price, category, stock)
                VALUES (:name, :price, :category, :stock)"""),
        product
    )
    db.commit()
    return {"status": "created"}


@router.get("/products/{product_id}")
def get_product(product_id: int, db=Depends(get_db)):
    result = db.execute(
        text("SELECT * FROM products WHERE id = :id"),
        {"id": product_id}
    ).fetchone()
    return dict(result._mapping)


@router.delete("/products/{product_id}")
def delete_product(product_id: int, db=Depends(get_db)):
    db.execute(
        text("DELETE FROM products WHERE id = :id"),
        {"id": product_id}
    )
    db.commit()
    return {"status": "deleted"}
