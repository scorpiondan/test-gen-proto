from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from data.mock_data import users, next_user_id

router = APIRouter(prefix="/users", tags=["Users"])

class UserCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    address: Optional[str] = None

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None

@router.get("/", summary="List all users")
def list_users():
    return {"data": users, "total": len(users)}

@router.get("/{user_id}", summary="Get a user by ID")
def get_user(user_id: int):
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    return user

@router.post("/", status_code=201, summary="Create a new user")
def create_user(body: UserCreate):
    if any(u["email"] == body.email for u in users):
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = {
        "id": next_user_id(),
        **body.dict(),
        "created_at": datetime.utcnow().isoformat(),
    }
    users.append(new_user)
    return new_user

@router.put("/{user_id}", summary="Update a user")
def update_user(user_id: int, body: UserUpdate):
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    for k, v in body.dict(exclude_unset=True).items():
        user[k] = v
    return user

@router.delete("/{user_id}", summary="Delete a user")
def delete_user(user_id: int):
    global users
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail=f"User {user_id} not found")
    users[:] = [u for u in users if u["id"] != user_id]
    return {"message": f"User {user_id} deleted"}
