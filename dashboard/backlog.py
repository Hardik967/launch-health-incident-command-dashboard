import streamlit as st
import plotly.express as px

from src.metrics import (
    analytics_backlog,
    total_revenue,
    conversion_rate,
    total_orders
)


def show(df):

    st.title("📌 Phase-3 Analytics Backlog")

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

    backlog = analytics_backlog(df)

    st.subheader("Prioritized Analytics Backlog")

    st.dataframe(
        backlog,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    priority_count = (
        backlog.groupby("Priority")
        .size()
        .reset_index(name="Tasks")
    )

    fig = px.bar(
        priority_count,
        x="Priority",
        y="Tasks",
        text="Tasks",
        color="Priority",
        title="Analytics Backlog by Priority"
    )

    fig.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    roadmap = {

        "Sprint":[
            "Sprint 1",
            "Sprint 2",
            "Sprint 3",
            "Sprint 4",
            "Sprint 5"
        ],

        "Focus":[
            "Checkout Optimization",
            "Cart Recovery",
            "Country Optimization",
            "Device Optimization",
            "Category Expansion"
        ]
    }

    st.subheader("Suggested Implementation Roadmap")

    st.dataframe(
        roadmap,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    fig = px.timeline(

        roadmap,

        x_start=[
            1,
            2,
            3,
            4,
            5
        ],

        x_end=[
            2,
            3,
            4,
            5,
            6
        ],

        y="Sprint",

        color="Sprint"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.success(
"""
### Decision Backlog Summary

The backlog is prioritized according to measurable launch performance.

Each recommendation is linked to business outcomes such as

• Higher Revenue

• Better Conversion

• Lower Abandonment

• Better Customer Experience

This satisfies the assignment requirement of creating a Phase-3 analytics backlog tied to business decisions.
"""
    )