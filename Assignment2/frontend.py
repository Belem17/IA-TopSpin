import streamlit as st
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OrdinalEncoder, OneHotEncoder, MinMaxScaler


def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


local_css("style.css")

theme = st.context.theme
if theme == "light":
    st.set_page_config(page_title="Fraud Detection", page_icon="assets/logo-light.svg")
    st.logo(
        "assets/textlogo-light.svg", icon_image="assets/logo-light.svg", size="small"
    )
else:
    st.set_page_config(page_title="Fraud Detection", page_icon="assets/logo-dark.svg")
    st.logo("assets/textlogo-dark.svg", icon_image="assets/logo-dark.svg", size="small")

with st.sidebar:
    with st.form("fraud_form"):
        trans_amount = st.number_input("Transaction Amount", min_value=1)

        hour_of_day = st.number_input("Hour of day", min_value=0, max_value=23)

        isweekend = st.checkbox("Is weekend?")

        num_items = st.number_input("Number of items", min_value=1)

        age = st.slider("Age", min_value=10, max_value=100, value=25)

        numb_trans = st.number_input("Number of previous transactions", min_value=0)

        dist = st.number_input("Distance from Home", min_value=1)
        device_options = ["Phone", "PC", "Bank", "ATM", "Not known"]
        device = st.selectbox("Device Type:", device_options)
        store_options = [
            "Online",
            "Retail",
            "Grocery",
            "Electronics",
            "Pharmacy",
            "Other",
        ]
        store_type = st.selectbox("Store Type", store_options)

        network_quality_options = ["Poor", "Fair", "Good", "Excellent"]
        network_quality = st.selectbox("Network Quality:", network_quality_options)
        velocity_score_options = ["Very Low", "Low", "Average", "High", "Very High"]
        velocity_score = st.selectbox("Network Velocity Score:", velocity_score_options)

        submitted = st.form_submit_button("Send Data", use_container_width=True)

if submitted:
    network_map = {"Poor": 0, "Fair": 33, "Good": 66, "Excellent": 100}
    velocity_map = {
        "Very Low": 0.0,
        "Low": 2.5,
        "Average": 5.0,
        "High": 7.5,
        "Very High": 10.0,
    }
    question = pd.DataFrame(
        {
            "transaction_amount": [float(trans_amount)],
            "hour_of_day": [int(hour_of_day)],
            "is_weekend": [int(isweekend)],
            "num_items": [int(num_items)],
            "customer_age": [float(age)],
            "prev_transactions": [int(numb_trans)],
            "distance_from_home": [float(dist)],
            "device_type": [device],
            "network_quality": [network_map[network_quality]],
            "is_first_transaction": [int(numb_trans == 0)],
            "store_type": [store_type],
            "velocity_score": [velocity_map[velocity_score]],
        }
    )
    st.write(question)
    categorical_oh = ["store_type"]
    categorical_ord = ["device_type"]
    numerical_cols = ["transaction_amount", "customer_age"]

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "cat_oh",
                OneHotEncoder(categories=[store_options], handle_unknown="ignore"),
                categorical_oh,
            ),
            ("cat_ord", OrdinalEncoder(categories=[device_options]), categorical_ord),
            ("num", MinMaxScaler(), numerical_cols),
        ],
        remainder="passthrough",
    )

    fitter_df = pd.DataFrame(
        {
            "transaction_amount": [0, 10000],
            "hour_of_day": [0, 23],
            "is_weekend": [0, 1],
            "num_items": [0, 10000],
            "customer_age": [10, 100],
            "prev_transactions": [0, 10000],
            "distance_from_home": [0, 1000000],
            "device_type": ["Phone", "PC"],
            "network_quality": [0, 100],
            "is_first_transaction": [0, 1],
            "store_type": ["Online", "Retail"],
            "velocity_score": [0, 10],
        }
    )

    preprocessor.fit(fitter_df)
    st.write(preprocessor.transform(question))

    st.toast("Sent successfully")
else:
    with st.container():
        st.write("Please fill in the form and submit to see the prediction.")
