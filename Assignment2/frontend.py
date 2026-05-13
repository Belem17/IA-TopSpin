import streamlit as st
import pandas as pd
import numpy as np






st.header("Fraud Detection")

st.subheader("Input the necessary info below")

'''transaction_amount', 'hour_of_day', 'is_weekend', 'num_items',
       'customer_age', 'prev_transactions', 'distance_from_home',
       'device_type', 'network_quality', 'is_first_transaction', 'store_type',
       'velocity_score', 'is_fraud'],
      dtype='str')'''

trans_amount=st.number_input('transaction Amount',min_value=1)
hour_of_day=st.text_input('Hour of day',"Type here...")
isweekend=st.checkbox('Is weekend?')
num_items=st.number_input('Number of items',min_value=1)
age=st.slider("Age",min_value=10,max_value=100,value=25)
numb_trans=st.number_input("Number of previous trasactions",min_value=1)
dist=st.number_input("Distance from Home", min_value=1)
device=st.selectbox("Device Type:",["Phone","PC","Bank","ATM","not know"])
is_first_transac=st.checkbox("Is it the first transaction")
store_type = st.selectbox(
    "Store Type",
    ["Online", "Retail", "Grocery", "Electronics", "Pharmacy", "Other"]
)


