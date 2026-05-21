from sklearn.ensemble import GradientBoostingClassifier, HistGradientBoostingClassifier
from sklearn.svm import LinearSVC
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline
import kagglehub
import os
import pandas as pd
from sklearn.pipeline import make_pipeline
import joblib

path = kagglehub.dataset_download("waddahali/fraud-detection")
csv_path = os.path.join(path, "fraud.csv")
df = pd.read_csv(csv_path)
regras = {
    "transaction_amount": df["transaction_amount"].median(),
    "customer_age": df["customer_age"].median(),
    "distance_from_home": df["distance_from_home"].median(),
    "velocity_score": df["velocity_score"].median(),
    "network_quality": df["network_quality"].median(),
    "prev_transactions": 0,
    "hour_of_day": df["hour_of_day"].mode()[0],
    "device_type": df["device_type"].mode()[0],
    "is_weekend": df["is_weekend"].mode()[0],
    "num_items": df["num_items"].mode()[0],
    "is_first_transaction": df["is_first_transaction"].mode()[0],
    "store_type": df["store_type"].mode()[0],
}
joblib.dump(regras, "imputation_rules.pkl")
df = df.fillna(regras)
data = df.drop("is_fraud", axis=1)
y = df["is_fraud"]
skf = StratifiedKFold(n_splits=5)
model = Pipeline([
    ("preprocessor",StandardScaler()),
    ("smote",SMOTE(random_state=42)),
    ("classifier",GradientBoostingClassifier(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=3,
        random_state=0,
    ))]
)

scores = cross_val_score(model, data, y, scoring="f1", cv=skf)
model.fit(data, y)
joblib.dump(model, "gradient_boosting_model.pkl")

model = Pipeline([
    ("smote",SMOTE(random_state=42)),
    ("classifier",HistGradientBoostingClassifier(
        learning_rate=0.1, max_depth=3, max_iter=100, random_state=0
    ))]
)

scores = cross_val_score(model, data, y, scoring="f1", cv=skf)
model.fit(data, y)
joblib.dump(model, "hist_gradient_boosting_model.pkl")

model = Pipeline([
    ("preprocessor",StandardScaler()),
    ("smote",SMOTE(random_state=42)),
    ("classifier",LinearSVC(class_weight="balanced", random_state=0, tol=1e-5, max_iter=5000))]
    )
scores = cross_val_score(model, data, y, scoring="f1", cv=skf)
model.fit(data, y)
joblib.dump(model, "linear_svc_model.pkl")

model=Pipeline([
    ("Scaler",StandardScaler()),
    ("Smote", SMOTE(random_state=42)),
    ("Classifier",KNeighborsClassifier(n_neighbors=3,weights="distance",algorithm="auto"))]
)
scores=cross_val_score(model, data, y, scoring="f1", cv=skf)
model.fit(data,y)
joblib.dump(model,"KNeighbors_model.pkl")