"""Streamlit view for investigation reports."""


def format_status(status: str) -> str:
    if status == "pending_review":
        return "Analyst Review Required"
    return str(status).replace("_", " ").title()


def render_investigation(report: dict) -> None:
    import streamlit as st

    alert = report.get("alert", {})
    status = format_status(str(alert.get("status", "unknown")))

    st.subheader(f"Investigation Report: {report.get('transaction_id', 'Unknown')}")

    risk_columns = st.columns(3)
    risk_columns[0].metric("Risk Score", report.get("risk_score", 0))
    risk_columns[1].metric("Risk Level", report.get("risk_level", "Unknown"))
    risk_columns[2].metric("Status", status)

    st.markdown("#### Transaction Details")
    detail_rows = (
        ("Account", report.get("account_id", "Not available")),
        ("Amount", report.get("amount", "Not available")),
        ("Location", report.get("location", "Not available")),
        ("Timestamp", report.get("timestamp", "Not available")),
        ("Type", report.get("transaction_type", "Not available")),
    )
    for start in range(0, len(detail_rows), 3):
        columns = st.columns(3)
        for column, (label, value) in zip(columns, detail_rows[start:start + 3]):
            column.write(f"**{label}**")
            column.write(value)

    st.markdown("#### Triggered Rules")
    triggered_rules = report.get("triggered_rules", [])
    if triggered_rules:
        for rule in triggered_rules:
            st.markdown(
                f"- **{rule.get('rule', 'Rule')}**: "
                f"{rule.get('description', 'No description available.')}"
            )
    else:
        st.write("No suspicious conditions were detected.")

    st.markdown("#### Alert")
    st.write(f"**Priority:** {alert.get('priority', 'Not available')}")

    with st.expander("Raw investigation data"):
        st.json(report)
