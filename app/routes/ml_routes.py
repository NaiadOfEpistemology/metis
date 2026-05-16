from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.auth import get_current_user
from app import models
from app.ml_engine import run_prediction

router=APIRouter(prefix="/ml",tags=["ml"])
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.post("/predict")
def predict(db:Session=Depends(get_db), current_user=Depends(get_current_user)):
    latest_record=db.query(models.HealthData).filter(
        models.HealthData.user_id==current_user.id
    ).order_by(
        models.HealthData.created_at.desc()
    ).first()
    if not latest_record:
        raise HTTPException(
            status_code=404,
            detail="No health data found"
        )
    result=run_prediction(latest_record)
    prediction=models.Prediction(
        user_id=current_user.id,
        risk_level=result["risk"],
        confidence=result["confidence"]
    )
    db.add(prediction)
    db.commit()
    return {
    "risk": result["risk"],
    "confidence": result["confidence"],
    "derived_features": result["derived_features"],
    "shap_explanations": result["shap_explanations"]
}