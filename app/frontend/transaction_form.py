import streamlit as st


def render_transaction_form() -> dict:
    with st.form("transaction_form"):
        transaction_id = st.text_input("Transaction ID")
        account_id = st.text_input("Account ID")
        amount = st.number_input("Amount", min_value=0.0, step=100.0)
        location = st.text_input("Location")
        transaction_type = st.selectbox("Transaction Type", ["debit", "credit", "transfer"])
        account_balance = st.number_input("Available Balance", min_value=0.0, step=100.0)
        submitted = st.form_submit_button("Analyze")

    if submitted:
        return {
            "transaction_id": transaction_id,
            "account_id": account_id,
            "amount": amount,
            "location": location,
            "transaction_type": transaction_type,
            "account_balance": account_balance,
        }
    return {}
