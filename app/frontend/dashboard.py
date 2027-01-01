from datetime import datetime

import pandas as pd
import plotly.express as px
import requests
import streamlit as st

from app.frontend.investigation import render_investigation

st.set_page_config(
    page_title="LedgerGuard",
    page_icon=":shield:",
    layout="wide",
)


def api_get(api_url: str, path: str):
    response = requests.get(f"{api_url.rstrip('/')}{path}", timeout=5)
    response.raise_for_status()
    return response.json()


def api_post(api_url: str, path: str, payload: dict):
    response = requests.post(
        f"{api_url.rstrip('/')}{path}",
        json=payload,
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def mark_reviewed(api_url: str, transaction_id: str) -> None:
    try:
        reviewed = api_post(
            api_url,
            f"/investigations/{transaction_id}/review",
            {},
        )
        for state_key in ("investigations", "latest_batch_results"):
            st.session_state[state_key] = [
                {**item, **reviewed}
                if item.get("transaction_id") == transaction_id
                else item
                for item in st.session_state[state_key]
            ]
        latest_transaction = st.session_state.latest_transaction_result
        if (
            latest_transaction
            and latest_transaction.get("transaction_id") == transaction_id
        ):
            st.session_state.latest_transaction_result = {
                **latest_transaction,
                **reviewed,
            }
        st.success(f"Investigation {transaction_id} marked as reviewed.")
        st.rerun()
    except requests.RequestException as exc:
        st.error(f"Could not update investigation status: {exc}")


def load_investigations(api_url: str) -> list[dict]:
    try:
        return api_get(api_url, "/investigations")
    except requests.RequestException:
        return st.session_state.get("investigations", [])


if "investigations" not in st.session_state:
    st.session_state.investigations = []
if "latest_batch_results" not in st.session_state:
    st.session_state.latest_batch_results = []
if "latest_transaction_result" not in st.session_state:
    st.session_state.latest_transaction_result = None

st.title("LedgerGuard Fraud Monitoring")
st.caption("Rule-based transaction monitoring with AI-assisted investigation")

with st.sidebar:
    st.header("LedgerGuard")
    api_url = st.text_input("API URL", "http://127.0.0.1:8000")
    try:
        health = api_get(api_url, "/health")
        st.success("API connected")
    except requests.RequestException:
        health = None
        st.warning("API unavailable")

investigations = load_investigations(api_url)
if st.session_state.investigations:
    investigations = (
        st.session_state.investigations
        if not investigations
        else investigations
    )

total = len(investigations)
risk_counts = {
    level: sum(
        1
        for item in investigations
        if str(item.get("risk_level", "")).lower() == level.lower()
    )
    for level in ("Low", "Medium", "High")
}
flagged = sum(
    1 for item in investigations
    if item.get("risk_score", 0) > 0
)

metric_columns = st.columns(4)
metric_columns[0].metric("Total Analysed", total)
metric_columns[1].metric("Flagged", flagged)
metric_columns[2].metric("High Risk", risk_counts["High"])
metric_columns[3].metric("Awaiting Review", sum(
    1 for item in investigations
    if item.get("alert", {}).get("status") == "pending_review"
))

submit_tab, investigations_tab = st.tabs([
    "Submit Transactions",
    "Investigations",
])

with submit_tab:
    st.subheader("Analyze a single transaction")
    st.caption("Enter transaction details to run an immediate risk assessment.")
    with st.form("transaction_form", clear_on_submit=False):
        col1, col2 = st.columns(2)
        with col1:
            transaction_id = st.text_input("Transaction ID", placeholder="TXN-001")
            account_id = st.text_input("Account ID", placeholder="ACC-001")
            amount = st.number_input(
                "Transaction Amount",
                min_value=0.01,
                value=1000.0,
                step=100.0,
            )
            location = st.text_input("Location", placeholder="New York")
        with col2:
            transaction_type = st.selectbox(
                "Transaction Type",
                ["debit", "credit", "transfer"],
            )
            account_balance = st.number_input(
                "Account Balance",
                min_value=0.0,
                value=5000.0,
                step=100.0,
            )
            timestamp_date = st.date_input("Transaction Date", datetime.now())
            timestamp_time = st.time_input("Transaction Time", datetime.now().time())

        submitted = st.form_submit_button("Analyse Transaction", type="primary")

    if submitted:
        if not transaction_id or not account_id or not location:
            st.error("Transaction ID, Account ID, and Location are required.")
        else:
            payload = {
                "transaction_id": transaction_id.strip(),
                "account_id": account_id.strip(),
                "amount": float(amount),
                "location": location.strip(),
                "timestamp": datetime.combine(timestamp_date, timestamp_time).isoformat(),
                "transaction_type": transaction_type,
                "account_balance": float(account_balance),
            }
            try:
                result = api_post(api_url, "/transactions", payload)
                st.session_state.investigations = [
                    item for item in st.session_state.investigations
                    if item.get("transaction_id") != result["transaction_id"]
                ]
                st.session_state.investigations.append({**payload, **result})
                st.session_state.latest_transaction_result = {**payload, **result}
                st.success(
                    f"Transaction {result['transaction_id']} analysed: "
                    f"{result['risk_level']} risk"
                )
                st.rerun()
            except requests.RequestException as exc:
                st.error(f"Could not analyse transaction: {exc}")

    if st.session_state.latest_transaction_result:
        render_investigation(st.session_state.latest_transaction_result)
        latest_status = st.session_state.latest_transaction_result.get(
            "alert", {}
        ).get("status")
        if latest_status == "pending_review":
            transaction_id = st.session_state.latest_transaction_result[
                "transaction_id"
            ]
            if st.button(
                "Mark Latest Transaction Reviewed",
                key=f"review_latest_{transaction_id}",
            ):
                mark_reviewed(api_url, transaction_id)

    st.divider()
    st.subheader("Analyze a CSV batch")
    st.caption(
        "Upload multiple transactions at once. You can review the latest batch "
        "results here or open Investigations for the full history."
    )
    csv_template = (
        "transaction_id,account_id,amount,location,account_balance,"
        "timestamp,transaction_type\n"
        "TXN-001,ACC-001,75000,New York,100000,"
        "2026-01-10T02:15:00,debit\n"
    )
    st.download_button(
        "Download CSV template",
        data=csv_template,
        file_name="ledgerguard_transactions_template.csv",
        mime="text/csv",
    )
    uploaded_file = st.file_uploader(
        "Upload transaction CSV",
        type=["csv"],
        help=(
            "Required columns: transaction_id, account_id, amount, location, "
            "account_balance. Timestamp and transaction_type are optional."
        ),
    )
    if uploaded_file:
        try:
            data = pd.read_csv(uploaded_file)
            st.caption(f"{len(data)} transaction(s) found in the file.")
            st.dataframe(data, use_container_width=True)

            if st.button("Analyse Uploaded Transactions", type="primary"):
                required = {
                    "transaction_id",
                    "account_id",
                    "amount",
                    "location",
                    "account_balance",
                }
                missing = required - set(data.columns)
                if missing:
                    st.error(f"Missing required columns: {', '.join(sorted(missing))}")
                else:
                    batch_results = []
                    for _, row in data.iterrows():
                        payload = {
                            "transaction_id": str(row["transaction_id"]),
                            "account_id": str(row["account_id"]),
                            "amount": float(row["amount"]),
                            "location": str(row["location"]),
                            "timestamp": (
                                str(row["timestamp"])
                                if "timestamp" in data.columns and pd.notna(row["timestamp"])
                                else datetime.now().isoformat()
                            ),
                            "transaction_type": (
                                str(row["transaction_type"]).lower()
                                if "transaction_type" in data.columns
                                and pd.notna(row["transaction_type"])
                                else "debit"
                            ),
                            "account_balance": float(row["account_balance"]),
                        }
                        try:
                            result = api_post(api_url, "/transactions", payload)
                            st.session_state.investigations = [
                                item for item in st.session_state.investigations
                                if item.get("transaction_id") != result["transaction_id"]
                            ]
                            st.session_state.investigations.append({**payload, **result})
                            batch_results.append({**payload, **result})
                        except requests.RequestException as exc:
                            st.warning(
                                f"Skipped {payload['transaction_id']}: {exc}"
                            )
                    st.session_state.latest_batch_results = batch_results
                    st.success(
                        f"Analysed {len(batch_results)} of {len(data)} "
                        "transaction(s)."
                    )
                    if batch_results:
                        st.rerun()
        except Exception as exc:
            st.error(f"Could not read CSV: {exc}")

    if st.session_state.latest_batch_results:
        st.markdown("#### Latest batch results")
        batch_results = st.session_state.latest_batch_results
        batch_table = pd.DataFrame([
            {
                "Transaction ID": item.get("transaction_id"),
                "Risk Score": item.get("risk_score", 0),
                "Risk Level": item.get("risk_level", "Unknown"),
                "Status": (
                    str(item.get("alert", {}).get("status", "unknown"))
                    .replace("_", " ")
                    .title()
                ),
            }
            for item in batch_results
        ])
        st.dataframe(batch_table, use_container_width=True, hide_index=True)
        selected_batch_id = st.selectbox(
            "View a batch investigation",
            [item["transaction_id"] for item in batch_results],
            key="latest_batch_investigation",
        )
        batch_report = next(
            item for item in batch_results
            if item["transaction_id"] == selected_batch_id
        )
        render_investigation(batch_report)
        if batch_report.get("alert", {}).get("status") == "pending_review":
            if st.button(
                "Mark Batch Investigation Reviewed",
                key=f"review_batch_{selected_batch_id}",
            ):
                mark_reviewed(api_url, selected_batch_id)

with investigations_tab:
    search = st.text_input("Search by transaction ID")
    risk_filter = st.multiselect(
        "Filter by risk",
        ["Low", "Medium", "High"],
        default=[],
    )

    filtered = investigations
    if search:
        filtered = [
            item for item in filtered
            if search.lower() in str(item.get("transaction_id", "")).lower()
        ]
    if risk_filter:
        filtered = [
            item for item in filtered
            if item.get("risk_level") in risk_filter
        ]

    if filtered:
        table = pd.DataFrame([
            {
                "Transaction ID": item.get("transaction_id"),
                "Account ID": item.get("account_id", ""),
                "Amount": item.get("amount", ""),
                "Location": item.get("location", ""),
                "Risk Score": item.get("risk_score", 0),
                "Risk Level": item.get("risk_level"),
                "Status": (
                    str(item.get("alert", {}).get("status", ""))
                    .replace("_", " ")
                    .title()
                ),
            }
            for item in filtered
        ])
        st.dataframe(table, use_container_width=True)

        chart_data = pd.DataFrame([
            {"Risk Level": level, "Count": count}
            for level, count in risk_counts.items()
        ])
        chart = px.bar(
            chart_data,
            x="Risk Level",
            y="Count",
            color="Risk Level",
            color_discrete_map={
                "Low": "#2ca02c",
                "Medium": "#ff7f0e",
                "High": "#d62728",
            },
        )
        st.plotly_chart(chart, use_container_width=True)

        selected_id = st.selectbox(
            "View investigation",
            [item["transaction_id"] for item in filtered],
        )
        selected = next(
            item for item in filtered
            if item["transaction_id"] == selected_id
        )
        render_investigation(selected)
        if selected.get("alert", {}).get("status") == "pending_review":
            if st.button("Mark Reviewed", key=f"review_{selected_id}"):
                mark_reviewed(api_url, selected_id)
    else:
        st.info("No transactions match the current filters.")
