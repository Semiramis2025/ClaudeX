from fastapi import APIRouter, Depends
from sqlalchemy import text

router = APIRouter()


def get_db():
    pass


@router.get("/users/search")
def search_users(query: str, db=Depends(get_db)):
    result = db.execute(
        text(f"SELECT * FROM users WHERE name LIKE '%{query}%'")
    )
    users = result.fetchall()

    return [
        {
            "id": u.id,
            "name": u.name,
            "email": u.email,
            "password_hash": u.password_hash,
            "ssn": u.ssn
        }
        for u in users
    ]


@router.post("/users/bulk-import")
def bulk_import(users: list[dict], db=Depends(get_db)):
    imported = []
    for user_data in users:
        user = db.execute(
            text(f"""INSERT INTO users (name, email)
                     VALUES ('{user_data["name"]}',
                             '{user_data["email"]}')
                     RETURNING id""")
        )
        imported.append(user.fetchone().id)

    db.commit()
    return {"imported": len(imported), "ids": imported}


@router.get("/users/{user_id}")
def get_user(user_id, db=Depends(get_db)):
    user = db.execute(
        text(f"SELECT * FROM users WHERE id = {user_id}")
    ).fetchone()

    return dict(user._mapping)


@router.put("/users/{user_id}/role")
def update_role(user_id: int, role: str, db=Depends(get_db)):
    db.execute(
        text(f"UPDATE users SET role = '{role}' WHERE id = {user_id}")
    )
    db.commit()
    return {"status": "updated"}
