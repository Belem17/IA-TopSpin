import joblib
import numpy as np
import pandas as pd

regras = joblib.load("imputation_rules.pkl")

MODEL_NAMES = {
    1: "Gradient Boosting",
    2: "Hist Gradient Boosting",
    3: "Linear SVC",
    4: "KNeighbors",
}

MODEL_FILES = {
    1: "gradient_boosting_model.pkl",
    2: "hist_gradient_boosting_model.pkl",
    3: "linear_svc_model.pkl",
    4: "KNeighbors_model.pkl",
}

FEATURE_LABELS = {
    "transaction_amount": "Transaction Amount",
    "hour_of_day": "Hour of Day",
    "is_weekend": "Weekend",
    "num_items": "Number of Items",
    "customer_age": "Customer Age",
    "prev_transactions": "Previous Transactions",
    "distance_from_home": "Distance from Home",
    "device_type": "Device Type",
    "network_quality": "Network Quality",
    "is_first_transaction": "First Transaction",
    "store_type": "Store Type",
    "velocity_score": "Velocity Score",
    "amount_to_age_ratio": "Amount to Age Ratio",
    "distance_amount_multiplier": "Distance-Amount Multiplier",
}


def _sigmoid(x):
    """Logistic sigmoid for converting SVC decision distance to probability."""
    return 1.0 / (1.0 + np.exp(-x))


def prediction(question, number):
    """Run prediction and return a dict with label, probability, and model metadata."""
    if number not in MODEL_FILES:
        return None

    payload = joblib.load(MODEL_FILES[number])
    model = payload["pipeline"]
    overall_f1 = payload["f1_score"]
    f1_score_mean = (
        float(np.mean(overall_f1))
        if hasattr(overall_f1, "__len__")
        else float(overall_f1)
    )

    question = question.copy()
    question["amount_to_age_ratio"] = question["transaction_amount"] / (
        question["customer_age"] + 1
    )
    question["distance_amount_multiplier"] = (
        question["distance_from_home"] * question["transaction_amount"]
    )
    question = question.fillna(regras)

    label = int(model.predict(question)[0])

    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(question)[0]
        fraud_prob = float(proba[1])
    elif hasattr(model, "decision_function"):
        raw = model.decision_function(question)[0]
        fraud_prob = float(_sigmoid(raw))
    else:
        fraud_prob = float(label)

    importances = None
    importance_type = None
    if hasattr(model, "steps"):
        last_step_name = model.steps[-1][0]
        last_step = model.steps[-1][1]
    else:
        last_step_name = model.__class__.__name__
        last_step = model

    if hasattr(last_step, "feature_importances_"):
        importances = last_step.feature_importances_.tolist()
        importance_type = "importance"
    elif hasattr(last_step, "coef_"):
        importances = last_step.coef_[0].tolist()
        importance_type = "coefficient"
    if hasattr(model, "steps"):
        pipeline_steps = [
            {"name": name, "type": type(step).__name__} for name, step in model.steps
        ]
    else:
        pipeline_steps = [{"name": "classifier", "type": last_step_name}]

    return {
        "label": label,
        "fraud_probability": fraud_prob,
        "safe_probability": 1.0 - fraud_prob,
        "model_name": MODEL_NAMES[number],
        "model_number": number,
        "f1_score": f1_score_mean,
        "importances": importances,
        "importance_type": importance_type,
        "feature_names": list(question.columns),
        "pipeline_steps": pipeline_steps,
    }
