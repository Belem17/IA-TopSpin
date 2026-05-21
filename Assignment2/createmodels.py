import os
import joblib
import kagglehub
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.ensemble import GradientBoostingClassifier, HistGradientBoostingClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, RobustScaler, StandardScaler
from sklearn.svm import LinearSVC
from sklearn.utils.class_weight import compute_sample_weight
from imblearn.over_sampling import SMOTE
from imblearn.pipeline import Pipeline as ImbPipeline

path = kagglehub.dataset_download("waddahali/fraud-detection")
csv_path = os.path.join(path, "fraud.csv")
df = pd.read_csv(csv_path)
df["amount_to_age_ratio"] = df["transaction_amount"] / (df["customer_age"] + 1)
df["distance_amount_multiplier"] = df["distance_from_home"] * df["transaction_amount"]
X = df.drop("is_fraud", axis=1)
y = df["is_fraud"]


continuous_cols = [
    "transaction_amount",
    "customer_age",
    "distance_from_home",
    "velocity_score",
    "network_quality",
    "hour_of_day",
    "num_items",
    "prev_transactions",
    "amount_to_age_ratio",
    "distance_amount_multiplier",
]
categorical_cols = ["device_type", "store_type", "is_weekend", "is_first_transaction"]


skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)


regras = {
    col: df[col].median() if col in continuous_cols else df[col].mode()[0]
    for col in X.columns
}
regras["prev_transactions"] = 0
joblib.dump(regras, "imputation_rules.pkl")


tree_preprocessor = ColumnTransformer(
    transformers=[
        ("num", SimpleImputer(strategy="median", add_indicator=True), continuous_cols),
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore", sparse_output=False),
            categorical_cols,
        ),
    ]
)


model_gb_balanced = ImbPipeline(
    [
        ("preprocessor", tree_preprocessor),
        ("smote", SMOTE(random_state=42)),
        (
            "classifier",
            GradientBoostingClassifier(
                n_estimators=100, learning_rate=0.05, max_depth=5, random_state=42
            ),
        ),
    ]
)

scores_gb = cross_val_score(model_gb_balanced, X, y, scoring="roc_auc", cv=skf)
print("Gradient Boosting ROC-AUC:", scores_gb)

model_gb_balanced.fit(X, y)
joblib.dump(
    {"pipeline": model_gb_balanced, "f1_score": scores_gb},
    "gradient_boosting_model.pkl",
)


hist_preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore", sparse_output=False),
            categorical_cols,
        )
    ],
    remainder="passthrough",
)

model_hist = Pipeline(
    [
        ("preprocessor", hist_preprocessor),
        (
            "classifier",
            HistGradientBoostingClassifier(
                class_weight="balanced",
                learning_rate=0.05,
                max_depth=5,
                max_iter=150,
                random_state=42,
            ),
        ),
    ]
)

scores_hist = cross_val_score(model_hist, X, y, scoring="roc_auc", cv=skf)
print("Hist Gradient Boosting ROC-AUC:", scores_hist)

model_hist.fit(X, y)
joblib.dump(
    {"pipeline": model_hist, "f1_score": scores_hist},
    "hist_gradient_boosting_model.pkl",
)


linear_preprocessor = ColumnTransformer(
    transformers=[
        (
            "num",
            Pipeline(
                [
                    ("imp", SimpleImputer(strategy="median", add_indicator=True)),
                    ("scale", RobustScaler()),
                ]
            ),
            continuous_cols,
        ),
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore", sparse_output=False),
            categorical_cols,
        ),
    ]
)

model_svc = Pipeline(
    [
        ("preprocessor", linear_preprocessor),
        (
            "classifier",
            LinearSVC(
                class_weight="balanced", random_state=42, tol=1e-4, max_iter=10000
            ),
        ),
    ]
)

scores_svc = cross_val_score(model_svc, X, y, scoring="roc_auc", cv=skf)
print("Linear SVC ROC-AUC:", scores_svc)

model_svc.fit(X, y)
joblib.dump({"pipeline": model_svc, "f1_score": scores_svc}, "linear_svc_model.pkl")

model_knn = ImbPipeline(
    [
        ("preprocessor", linear_preprocessor),
        ("smote", SMOTE(random_state=42)),
        ("classifier", KNeighborsClassifier(n_neighbors=5, weights="distance")),
    ]
)

scores_knn = cross_val_score(model_knn, X, y, scoring="roc_auc", cv=skf)
print("KNeighbors ROC-AUC:", scores_knn)

model_knn.fit(X, y)
joblib.dump({"pipeline": model_knn, "f1_score": scores_knn}, "KNeighbors_model.pkl")
