import joblib
import pandas as pd

regras = joblib.load("imputation_rules.pkl")


def prediction(question,number):
    match number:
        case 1:
            model = joblib.load("'logistic_regression_model.pkl'")
            question.fillna(regras)
            model.predict(question)
        case _:
            return