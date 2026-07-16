import streamlit as st
import plotly.express as px

from src.metrics import (
    incident_summary,
    quality_metrics,
    conversion_rate,
    total_revenue
)


def show(df):

    st.title("🚨 Incident Command Center")

    incidents = incident_summary(df)

    quality = quality_metrics(df)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Revenue",
        f"${total_revenue(df):,.2f}"
    )

    c2.metric(
        "Conversion Rate",
        f"{conversion_rate(df)}%"
    )

    c3.metric(
        "Active Incidents",
        len(incidents)
    )

    st.divider()

    st.subheader("Incident Dashboard")

    if incidents.empty:

        st.success("✅ No active incidents detected.")

    else:

        st.dataframe(
            incidents,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    severity = (
        incidents.groupby("Severity")
        .size()
        .reset_index(name="Count")
    ) if not incidents.empty else None

    if severity is not None:

        fig = px.bar(
            severity,
            x="Severity",
            y="Count",
            text="Count",
            title="Incidents by Severity"
        )

        fig.update_traces(textposition="outside")

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    quality_df = {
        "Metric": [
            "Cart Abandonment",
            "Checkout Abandonment"
        ],
        "Value": [
            quality["cart_abandonment"],
            quality["checkout_abandonment"]
        ]
    }

    fig = px.bar(
        quality_df,
        x="Metric",
        y="Value",
        text="Value",
        title="Quality Metrics"
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    st.subheader("Recommended Actions")

    recommendations = []

    if quality["cart_abandonment"] > 40:
        recommendations.append(
            "Improve product pages and simplify Add-to-Cart flow."
        )

    if quality["checkout_abandonment"] > 30:
        recommendations.append(
            "Review checkout flow and payment process."
        )

    if conversion_rate(df) < 25:
        recommendations.append(
            "Optimize marketing campaigns and landing pages."
        )

    if total_revenue(df) == 0:
        recommendations.append(
            "Investigate purchase event tracking immediately."
        )

    if not recommendations:
        recommendations.append(
            "Platform health is stable. Continue monitoring KPIs."
        )

    for recommendation in recommendations:
        st.info(recommendation)

    st.divider()

    st.success(
        """
### Incident Command Summary

- Critical business metrics are monitored continuously.
- High abandonment rates generate actionable alerts.
- Conversion performance is evaluated against thresholds.
- Each detected issue includes a recommended business action.
"""
    )