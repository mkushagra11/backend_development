from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.schema import UserSchema
from app.helper import hashed_password, verifyPassword, createAccessToken
from app.models.auth import Registration, Login
from fastapi.responses import JSONResponse

router = APIRouter(prefix="/auth")
@router.post("/register")
def register(data: Registration, db:Annotated[Session,Depends(get_db)]):
    existing_user = db.query(UserSchema).filter(UserSchema.email == data.email).first()
    if existing_user:
        return JSONResponse({"detail":"User with this email already exists"},status_code=400)
    #Create a user
    user = UserSchema(
        username=data.username,
        email=data.email,
        password= hashed_password(data.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return JSONResponse({"detail":"User created successfully","user": user},status_code=200)
@router.post("/login")
def login(data:Login, db:Annotated[Session,Depends(get_db)]):
    user = db.query(UserSchema).filter(UserSchema.email == data.email).first()
    if not user:
        return JSONResponse({"detail":"User does not exist"},status_code=404)
    if not verifyPassword(data.password, user.password):
        return JSONResponse({"detail":"Incorrect email or password"},status_code=400)
    payload = {
        "id": user.id,
        "email": user.email,
        "username": user.username,
    }
    token = createAccessToken(payload)
    payload["access_token"] = "Bearer" + token
    return JSONResponse({"detail":"Successfully logged in","user_data": payload},status_code=200)




