from fastapi import APIRouter, HTTPException, Depends, status
from app.database.database import get_db
from app.models import users
from app.schemas.user_schemas import User, UserOut
from sqlalchemy.orm import Session
from app.settings.auth import hash

router = APIRouter(prefix="/v1", tags=["Users"])

@router.post("/register/", status_code=201,response_model=UserOut)
def create_user(user : User, db : Session = Depends(get_db)):
    user_exists = db.query(users.Users).filter(users.Users.username==user.username).first()
    if user_exists:
        raise HTTPException(status_code=404, detail="user already exists")
    hashed_password = hash(user.password)
    user.password = hashed_password
    add_user = users.Users(**user.model_dump())
    db.add(add_user)
    db.commit()
    db.refresh(add_user)
    return add_user

@router.post("/login/")
def login_user(user : User, db : Session = Depends(get_db)):
    user_exists = db.query(users.Users).filter(users.Users.username==user.username).first()
    if not user_exists:
        raise HTTPException(status_code=403, detail="Invalid Credentials")
    return {"message": "User Logged in Successfully"}