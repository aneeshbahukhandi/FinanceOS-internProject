import streamlit as st
import pandas as pd
import requests
import plotly.express as px

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="FinanceOS Dashboard",
    page_icon="💰",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.main {
    background-color: #0b1020;
}

.metric-container {
    background: #111827;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #374151;
}

.metric-title {
    color: #9ca3af;
    font-size: 14px;
}

.metric-value {
    font-size: 32px;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# HEADER
# ==================================================

st.title("💰 FinanceOS Dashboard")
st.caption("Cash Flow Forecasting & Customer Risk Analytics")

# ==================================================
# API CALLS
# ==================================================

cash = requests.get(
    f"{API_URL}/cashflow/position"
).json()

risk = requests.get(
    f"{API_URL}/predictions/risk"
).json()

recommendations = requests.get(
    f"{API_URL}/recommendations/actions"
).json()

forecast = requests.get(
    f"{API_URL}/predictions/cashflow"
).json()

risk_df = pd.DataFrame(risk)
rec_df = pd.DataFrame(recommendations)

# ==================================================
# KPI SECTION
# ==================================================

high_risk = len(
    risk_df[risk_df["risk_score"] >= 30]
)

forecast_value = forecast["predicted_inflow_30_days"]

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "💰 Cash Balance",
        f"₹ {cash['cash_balance']:,.0f}"
    )

with c2:
    st.metric(
        "⚠️ High Risk Customers",
        high_risk
    )

with c3:
    st.metric(
        "📈 30-Day Forecast",
        f"₹ {forecast_value:,.0f}"
    )

st.divider()

# ==================================================
# TABS
# ==================================================

tab1, tab2, tab3 = st.tabs(
    [
        "Cash Flow",
        "Risk Analysis",
        "Recommendations"
    ]
)

# ==================================================
# CASH FLOW TAB
# ==================================================

with tab1:

    st.subheader("Current Cash Position")

    st.success(
        f"Available Cash: ₹ {cash['cash_balance']:,.0f}"
    )

    st.subheader("30-Day Forecast")

    days = list(range(1, 31))

    values = [
        forecast_value / 30 * d
        for d in days
    ]

    forecast_df = pd.DataFrame({
        "Day": days,
        "Forecast": values
    })

    fig = px.area(
        forecast_df,
        x="Day",
        y="Forecast",
        title="Expected Cash Inflow (30 Days)"
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# RISK TAB
# ==================================================

with tab2:

    st.subheader(
        "Risk Score Distribution"
    )

    fig = px.histogram(
        risk_df,
        x="risk_score",
        nbins=10,
        title="Customer Risk Distribution"
    )

    fig.update_layout(
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader(
        "Top 10 Risk Customers"
    )

    top_risk = (
        risk_df
        .sort_values(
            "risk_score",
            ascending=False
        )
        .head(10)
        .copy()
    )

    top_risk["risk_score"] = (
        top_risk["risk_score"]
        .round(2)
    )

    top_risk["amount"] = (
        top_risk["amount"]
        .apply(lambda x: f"₹ {x:,.0f}")
    )

    st.dataframe(
        top_risk,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        top_risk,
        x="customer_id",
        y="risk_score",
        color="risk_score",
        title="Top Risk Customers"
    )

    fig.update_layout(
        template="plotly_dark",
        height=500
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==================================================
# RECOMMENDATIONS TAB
# ==================================================

with tab3:

    st.subheader(
        "Recommendation Summary"
    )

    rec_summary = (
        rec_df["action"]
        .value_counts()
        .reset_index()
    )

    rec_summary.columns = [
        "action",
        "count"
    ]

    col1, col2 = st.columns([1, 1])

    with col1:
        st.dataframe(
            rec_summary,
            use_container_width=True,
            hide_index=True
        )

    with col2:

        pie = px.pie(
            rec_summary,
            names="action",
            values="count",
            title="Recommendation Distribution"
        )

        pie.update_layout(
            template="plotly_dark",
            height=400
        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )

    st.subheader(
        "Recommended Actions"
    )

    display_rec = rec_df.copy()

    display_rec["risk_score"] = (
        display_rec["risk_score"]
        .round(2)
    )

    st.dataframe(
        display_rec,
        use_container_width=True,
        hide_index=True
    )

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "FinanceOS | FastAPI + Streamlit + Predictive Analytics Dashboard"
)