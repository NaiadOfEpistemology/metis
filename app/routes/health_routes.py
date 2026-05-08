from fastapi import *
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app import models,schemas
from app.auth import get_current_user
router=APIRouter(prefix="/health",tags=["health"])
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.post("/data")
def add_health_data(payload:schemas.HealthDataInput, db:Session=Depends(get_db), current_user=Depends(get_current_user)):
    record=models.HealthData(
        user_id=current_user.id,
        sleep_hours=payload.sleep_hours,
        step_count=payload.step_count,
        resting_hr=payload.resting_hr,
        calories_burned=payload.calories_burned,
        stand_time=payload.stand_time,
        mood_score=payload.mood_score,
        work_hours=payload.work_hours
    )
    db.add(record)
    db.commit()
    return {"message":"Health data stored."}