from sqlalchemy import *
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db import Base
class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    email=Column(String,unique=True,index=True,nullable=False)
    password_hash=Column(String,nullable=False)
    is_verified=Column(Boolean,default=False)
    created_at=Column(DateTime, server_default=func.now())
class VerificationToken(Base):
    __tablename__="verification_tokens"
    id=Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"))
    token=Column(String,unique=True,index=True,nullable=False)
    expires_at=Column(DateTime,nullable=False)
    user=relationship("User")
class HealthData(Base):
    __tablename__="health_data"
    id=Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"))
    sleep_hours=Column(Float,nullable=False)
    step_count=Column(Integer,nullable=False)
    resting_hr=Column(Integer,nullable=True)
    calories_burned=Column(Float,nullable=True)
    stand_time=Column(Float,nullable=True)
    mood_score=Column(Integer,nullable=True)
    work_hours=Column(Float,nullable=True)
    created_at=Column(DateTime,default=datetime.utcnow)
    user=relationship("User")
class Prediction(Base):
    __tablename__="predictions"
    id=Column(Integer,primary_key=True,index=True)
    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"))
    risk_level=Column(String,nullable=False)
    confidence=Column(Float,nullable=False)
    explanation=Column(JSON,nullable=True)
    created_at=Column(DateTime,default=datetime.utcnow)
    user=relationship("User")