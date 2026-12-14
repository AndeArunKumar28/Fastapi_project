from pydantic import BaseModel, EmailStr
from datetime import datetime

class User(BaseModel):
    username : EmailStr
    password : str

class UserOut(BaseModel):
    id : int
    username : EmailStr
    created_at : datetime