from pydantic import BaseModel, EmailStr
from database import user_load_data

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserInJson(BaseModel):
    username: str
    email: EmailStr
    hashed_password: str

class UserResponse(BaseModel):
    username: str
    email: EmailStr

def get_user_from_json(username: str)->UserInJson | None:
    db = user_load_data()
    user_raw = db.get(username)
    if not user_raw:
        return None
    return UserInJson(**user_raw)