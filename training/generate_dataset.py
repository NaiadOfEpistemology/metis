import random
from datetime import datetime, timedelta
import pandas as pd

rows = []
base_date = datetime.utcnow()
for _ in range(5000):
    sleep_hours = round(random.uniform(3, 10), 1)
    step_count = random.randint(500, 20000)
    resting_hr = random.randint(45, 110)
    calories_burned = random.randint(120, 4000)
    stand_time = round(random.uniform(1, 16), 1)
    mood_score = random.randint(1, 10)
    work_hours = round(random.uniform(0, 16), 1)
    # Missing HR data
    if random.random() < 0.05:
        resting_hr = None
    # Missing mood data
    if random.random() < 0.08:
        mood_score = None
    # Outlier steps
    if random.random() < 0.02:
        step_count = random.randint(30000, 70000)
    # Occasional sleep tracking failure
    if random.random() < 0.02:
        sleep_hours = round(random.uniform(0, 2), 1)
    fatigue_index = work_hours / (sleep_hours + 1)
    recovery_ratio = (
        sleep_hours / resting_hr
        if resting_hr is not None
        else 0
    )
    activity_density = step_count / (work_hours + 1)
    risk_score = 0
    # Sleep impact
    if sleep_hours < 5:
        risk_score += 2
    elif sleep_hours < 6:
        risk_score += 1
    # Workload impact
    if work_hours > 10:
        risk_score += 2
    elif work_hours > 8:
        risk_score += 1
    # Activity impact
    if step_count < 2500:
        risk_score += 2
    elif step_count < 5000:
        risk_score += 1
    # Mood impact
    if mood_score is not None:
        if mood_score < 4:
            risk_score += 2
        elif mood_score < 6:
            risk_score += 1
    # Heart rate impact
    if resting_hr is not None and resting_hr > 90:
        risk_score += 1
    # Derived feature impact
    if fatigue_index > 1.5:
        risk_score += 1
    if recovery_ratio != 0 and recovery_ratio < 0.07:
        risk_score += 1
    if risk_score <= 2:
        risk = "LOW"
    elif risk_score <= 5:
        risk = "MEDIUM"
    else:
        risk = "HIGH"
    timestamp = (
        base_date
        - timedelta(
            days=random.randint(0, 180),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59)
        )
    )
    rows.append({
        "sleep_hours": sleep_hours,
        "step_count": step_count,
        "resting_hr": resting_hr,
        "calories_burned": calories_burned,
        "stand_time": stand_time,
        "mood_score": mood_score,
        "work_hours": work_hours,
        "fatigue_index": fatigue_index,
        "recovery_ratio": recovery_ratio,
        "activity_density": activity_density,
        "risk": risk,
        "timestamp": timestamp
    })
df = pd.DataFrame(rows)
df = df.sample(frac=1).reset_index(drop=True)
df.to_csv("behavioral_dataset.csv", index=False)
print("Dataset generated.\n")
print("Risk distribution:")
print(df["risk"].value_counts())
print("\nMissing values:")
print(df.isnull().sum())