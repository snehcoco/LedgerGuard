import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="LedgerGuard", page_icon="LG", layout="wide")
st.title("LedgerGuard Fraud Monitoring")

api_url = st.sidebar.text_input("API URL", "http://127.0.0.1:8000")
st.sidebar.caption("Submit a transaction or use the backend API directly.")

transactions = []
if transactions:
    st.dataframe(pd.DataFrame(transactions))
else:
    st.info("No transactions loaded.")
