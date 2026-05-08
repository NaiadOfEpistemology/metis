import joblib
import pandas as pd
import shap
import numpy as np
from app.nlp_engine import generate_nlp_insight
model=joblib.load("training/model.pkl")
imputer=joblib.load("training/imputer.pkl")
explainer=shap.TreeExplainer(model, feature_perturbation="tree_path_dependent")
feature_columns=joblib.load("training/feature_columns.pkl")
def build_features(record):
    fatigue_index=record.work_hours/(record.sleep_hours+1)
    recovery_ratio=0
    if record.resting_hr:
        recovery_ratio=record.sleep_hours/record.resting_hr
    activity_density=record.step_count/(record.work_hours+1)
    return {
        "sleep_hours":record.sleep_hours,
        "step_count":record.step_count,
        "resting_hr":record.resting_hr,
        "calories_burned":record.calories_burned,
        "stand_time":record.stand_time,
        "mood_score":record.mood_score,
        "work_hours":record.work_hours,
        "fatigue_index":fatigue_index,
        "recovery_ratio":recovery_ratio,
        "activity_density":activity_density
    }
def generate_shap_explanations(frame, prediction):
    transformed = imputer.transform(frame)
    shap_values = explainer.shap_values(transformed)
    class_index = list(model.classes_).index(prediction)
    if isinstance(shap_values, list):

        values = shap_values[class_index][0]

    else:

        values = shap_values
        if len(values.shape) == 3:
            values = values[0, :, class_index]
        elif len(values.shape) == 2:
            values = values[0]
    feature_scores = []
    for feature, value in zip(feature_columns, values):
        scalar_value = np.array(value).item()
        feature_scores.append({
            "feature": feature,
            "impact": round(abs(float(scalar_value)), 5),
            "effect": (
                f"increased_{prediction.lower()}_probability"
                if scalar_value > 0
                else f"decreased_{prediction.lower()}_probability"
            )
        })
    ranked = sorted(feature_scores,key=lambda x: x["impact"],reverse=True)
    return ranked[:3]
def run_prediction(record):
    features=build_features(record)
    frame=pd.DataFrame([features])
    frame=frame.reindex(columns=feature_columns)
    transformed=imputer.transform(frame)
    prediction=model.predict(transformed)[0]
    shap_explanations=generate_shap_explanations(frame,prediction)
    nlp_insight=generate_nlp_insight(prediction,shap_explanations)
    probabilities=model.predict_proba(transformed)[0]
    confidence=max(probabilities)
    return {
        "risk":prediction,
        "confidence":round(float(confidence),4),
        "derived_features": features,
        "shap_explanations":shap_explanations,
        "insight":nlp_insight
    }
