import joblib
import pandas as pd

regras = joblib.load("imputation_rules.pkl")


def prediction(question, number):
    match number:
        case 1:
            model = joblib.load("gradient_boosting_model.pkl")
        case 2:
            model = joblib.load("hist_gradient_boosting_model.pkl")
        case 3:
            model = joblib.load("linear_svc_model.pkl")
        case _:
            return None

    question = question.fillna(regras)
    return model.predict(question)
