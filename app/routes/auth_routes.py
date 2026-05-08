from sqlalchemy.orm import Session
from fastapi import APIRouter,Depends,HTTPException
from app.auth import *
from app.db import SessionLocal
from app import models,schemas
from app.email_utils import send_verification_email
from datetime import datetime, timedelta
router=APIRouter(prefix="/auth",tags=["auth"])
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.post("/signup")
def signup(user: schemas.UserSignup, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email is already registered.")
    hashed_password = hash_password(user.password)
    new_user = models.User(email=user.email, password_hash=hashed_password,is_verified=False)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    code = create_verification_code()
    expiry = get_token_expiry()
    verification = models.VerificationToken(user_id=new_user.id,token=code,expires_at=expiry)
    db.add(verification)
    db.commit()
    send_verification_email(new_user.email, code)
    return {"message": "user created, check email to verify account"}
@router.post("/login")
def login(user:schemas.UserLogin,db:Session=Depends(get_db)):
    existing_user=db.query(models.User).filter(models.User.email==user.email).first()
    if not existing_user:
        raise HTTPException(status_code=404,detail="User not found.")
    if not existing_user.is_verified:
        raise HTTPException(status_code=403,detail="Email not verified")
    if not verify_password(user.password,existing_user.password_hash):
        raise HTTPException(status_code=401,detail="Incorrect email or password.")
    token=create_access_token({"sub":existing_user.email})
    return {"message":"Login successful","access_token":token,"token_type":"bearer"}
@router.post("/verify")
def verify_account(payload: schemas.VerifyCode, db: Session = Depends(get_db)):

    record = db.query(models.VerificationToken).filter(
        models.VerificationToken.token == payload.code
    ).first()
    if not record:
        raise HTTPException(status_code=400, detail="Invalid code.")

    if record.expires_at < datetime.utcnow():
        raise HTTPException(status_code=400, detail="Code expired.")
    if payload.code != record.token:
        raise HTTPException(status_code=400, detail="Invalid code.")
    user = db.query(models.User).filter(
        models.User.id == record.user_id
    ).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    record=db.query(models.VerificationToken).filter(
    models.VerificationToken.user_id==user.id
).first()
    user.is_verified = True
    db.delete(record)
    db.commit()
    return {"message": "Account verified"}