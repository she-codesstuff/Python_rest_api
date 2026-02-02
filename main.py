from typing import List
from uuid import UUID
from fastapi import FastAPI , HTTPException
from models import User, Gender, Roles

app = FastAPI()

db: List[User] = [
    User(
        id=UUID("ef44cb91-0c93-44b3-8983-e025cb88d53b"),
        first_name="Geetha",
        last_name="k c",
        middle_name=None,
        gender=Gender.female,
        roles=[Roles.family_guardian]
    ),
    User(
        id=UUID("0530ffee-13c2-44b2-a0ae-c9acb2efce01"),
        first_name="Padma",
        last_name="ma",
        gender=Gender.female,
        roles=[Roles.patient]
    )
]

@app.get("/api/v1/users")
async def fetch_users():
    return db

@app.post("/api/v1/users")
async def register_user(user: User):
    db.append(user)
    return {"id": user.id}

@app.delete("/api/v1/users{user_id}")
async def delete_user(user_id: UUID):
    for user in db:
        if user.id == user_id:
            db.remove(user)
            return
        raise HTTPException(
              status_code=404,
              detail=f"User with id:{user_id} does not exist"
            )
        

