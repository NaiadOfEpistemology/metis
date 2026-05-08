import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from sklearn.impute import SimpleImputer
df = pd.read_csv("training/behavioral_dataset.csv")
if "timestamp" in df.columns:
    df = df.drop("timestamp", axis=1)
X = df.drop("risk", axis=1)
y = df["risk"]
imputer = SimpleImputer(strategy="median")
X = pd.DataFrame(
    imputer.fit_transform(X),
    columns=X.columns
)
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
model = RandomForestClassifier(
    n_estimators=120,
    max_depth=8,
    min_samples_split=8,
    min_samples_leaf=4,
    max_features="sqrt",
    random_state=42
)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"\nAccuracy: {accuracy:.4f}\n")
print(classification_report(y_test, predictions))
joblib.dump(model, "training/model.pkl")
joblib.dump(imputer, "training/imputer.pkl")
joblib.dump(list(X.columns), "training/feature_columns.pkl")
print("\nModel and imputer saved")