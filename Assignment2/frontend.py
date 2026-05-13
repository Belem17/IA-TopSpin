import streamlit as st
import pandas as pd
import numpy as np






st.header("Fraud Detection")

st.subheader("Input the necessary info below")

with st.form("fraud_form"):

    trans_amount = st.number_input(
        'Transaction Amount',
        min_value=1
    )

    hour_of_day = st.number_input(
        'Hour of day',
        min_value=0,
        max_value=23
    )

    isweekend = st.checkbox('Is weekend?')

    num_items = st.number_input(
        'Number of items',
        min_value=1
    )

    age = st.slider(
        "Age",
        min_value=10,
        max_value=100,
        value=25
    )

    numb_trans = st.number_input(
        "Number of previous transactions",
        min_value=1
    )

    dist = st.number_input(
        "Distance from Home",
        min_value=1
    )

    device = st.selectbox(
        "Device Type:",
        ["Phone", "PC", "Bank", "ATM", "Not known"]
    )

    is_first_transac = st.checkbox(
        "Is it the first transaction"
    )

    store_type = st.selectbox(
        "Store Type",
        [
            "Online",
            "Retail",
            "Grocery",
            "Electronics",
            "Pharmacy",
            "Other"
        ]
    )

    network_quality = st.selectbox(
        "Network Quality:",
        ['Poor', 'Fair', 'Good', 'Excellent']
    )

    velocity_score = st.selectbox(
        "Network Velocity Score:",
        [
            "Very Low",
            "Low",
            "Average",
            "High",
            "Very High"
        ]
    )

    submitted = st.form_submit_button("Send Data")
if submitted:
    question = pd.DataFrame({
        'transaction_amount': [trans_amount],
        'hour_of_day': [hour_of_day],
        'is_weekend': [isweekend],
        'num_items': [num_items],
        'customer_age': [age],
        'prev_transactions': [numb_trans],
        'distance_from_home': [dist],
        'device_type': [device],
        'network_quality': [network_quality],
        'is_first_transaction': [is_first_transac],
        'store_type': [store_type],
        'velocity_score': [velocity_score]
    })

    st.toast("Sent successfully")
