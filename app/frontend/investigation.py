"""Streamlit view for investigation reports."""


def render_investigation(report: dict) -> None:
    import streamlit as st

    st.subheader(f"Investigation: {report.get('transaction_id', 'Unknown')}")
    st.json(report)
