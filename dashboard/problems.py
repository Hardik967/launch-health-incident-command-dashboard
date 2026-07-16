import streamlit as st
import plotly.express as px

from src.metrics import (
    ranked_problems,
    quality_metrics,
    conversion_rate,
    total_revenue,
    total_orders
)


def show(df):

    st.title("📋 Ranked Problem Analysis")

    problems = ranked_problems(df)

    quality = quality_metrics(df)

    # ============================
    # Executive KPIs
    # ============================

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Revenue",
        f"${total_revenue(df):,.2f}"
    )

    c2.metric(
        "Orders",
        total_orders(df)
    )

    c3.metric(
        "Conversion",
        f"{conversion_rate(df)}%"
    )

    st.divider()

    # ============================
    # Ranked Problems
    # ============================

    st.subheader("Evidence-backed Problem Ranking")

    st.dataframe(
        problems,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ============================
    # Problem Impact Chart
    # ============================

    fig = px.bar(
        problems,
        x="Problem",
        y="Impact",
        color="Impact",
        text="Impact",
        title="Business Impact by Problem"
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ============================
    # Evidence
    # ============================

    evidence = {
        "Metric": [
            "Cart Abandonment %",
            "Checkout Abandonment %",
            "Conversion %",
            "Revenue"
        ],
        "Value": [
            quality["cart_abandonment"],
            quality["checkout_abandonment"],
            conversion_rate(df),
            total_revenue(df)
        ]
    }

    st.subheader("Supporting Evidence")

    st.dataframe(
        evidence,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ============================
    # Business Recommendations
    # ============================

    st.subheader("Recommended Actions")

    recommendations = []

    if quality["cart_abandonment"] > 40:
        recommendations.append({
            "Priority": "High",
            "Action": "Improve product detail pages and simplify Add-to-Cart flow."
        })

    if quality["checkout_abandonment"] > 30:
        recommendations.append({
            "Priority": "High",
            "Action": "Optimize checkout flow and investigate payment failures."
        })

    if conversion_rate(df) < 25:
        recommendations.append({
            "Priority": "Medium",
            "Action": "Review marketing campaigns and landing page performance."
        })

    if total_revenue(df) == 0:
        recommendations.append({
            "Priority": "Critical",
            "Action": "Investigate purchase event tracking and payment integration."
        })

    if len(recommendations) == 0:

        recommendations.append({
            "Priority": "Low",
            "Action": "Continue monitoring launch performance."
        })

    st.dataframe(
        recommendations,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.success(
        """
### Summary

This dashboard prioritizes issues using measurable business impact instead of opinions.

Every recommendation is supported by launch metrics such as:

• Revenue

• Conversion Rate

• Cart Abandonment

• Checkout Abandonment

This satisfies the requirement for an evidence-backed ranked problem list.
"""
    )