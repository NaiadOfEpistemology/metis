from datetime import datetime,timedelta
import os
import secrets
from dotenv import load_dotenv
from passlib.context import CryptContext
from jose import jwt, JWTError
import random
from fastapi import *
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.db import SessionLocal
from app import models
load_dotenv()
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")
SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=60*24
def hash_password(password: str):
    password = password[:72] 
    return pwd_context.hash(password)
def verify_password(password: str, password_hash: str):
    password = password[:72]
    return pwd_context.verify(password, password_hash)
def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
def create_verification_code():
    return str(secrets.randbelow(900000)+100000)
def get_token_expiry():
    return datetime.utcnow()+timedelta(minutes=15)
security=HTTPBearer()
def get_current_user(credentials:HTTPAuthorizationCredentials=Depends(security)):
    token=credentials.credentials
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        email=payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=401,detail="Invalid token")
    db=SessionLocal()
    user=db.query(models.User).filter(models.User.email==email).first()
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    return user