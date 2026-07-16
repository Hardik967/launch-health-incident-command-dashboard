import streamlit as st
import plotly.express as px

from src.metrics import (
    retention_summary,
    purchase_frequency,
    registrations_by_day,
    repeat_purchase_distribution,
    top_ltv_users
)


def show(df):

    st.title("👥 Customer Retention Analytics")

    summary = retention_summary(df)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "New Customers",
        f"{summary['new_users']:,}"
    )

    c2.metric(
        "Returning Customers",
        f"{summary['returning_users']:,}"
    )

    c3.metric(
        "Retention Rate",
        f"{summary['retention_rate']}%"
    )

    st.divider()

    # ======================================
    # Daily Registrations
    # ======================================

    registrations = registrations_by_day(df)

    fig = px.line(
        registrations,
        x="day",
        y="Users",
        markers=True,
        title="Daily User Registrations"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    left, right = st.columns(2)

    # ======================================
    # Purchase Frequency
    # ======================================

    with left:

        frequency = purchase_frequency(df)

        fig = px.histogram(
            frequency,
            x="Purchases",
            nbins=15,
            title="Purchase Frequency"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ======================================
    # Repeat Purchase Distribution
    # ======================================

    with right:

        repeat = repeat_purchase_distribution(df)

        fig = px.bar(
            repeat,
            x="Purchase Count",
            y="Users",
            text="Users",
            title="Repeat Purchase Distribution"
        )

        fig.update_traces(textposition="outside")

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # ======================================
    # Customer Lifetime Value
    # ======================================

    st.subheader("Top Customers by Lifetime Value")

    ltv = top_ltv_users(df)

    st.dataframe(
        ltv.head(20),
        use_container_width=True,
        hide_index=True
    )

    fig = px.histogram(
        ltv,
        x="LTV",
        nbins=20,
        title="Customer Lifetime Value Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    st.success(
        f"""
### Retention Insights

• New Customers: **{summary['new_users']:,}**

• Returning Customers: **{summary['returning_users']:,}**

• Retention Rate: **{summary['retention_rate']}%**

• Repeat purchase behavior indicates customer loyalty.

• High-LTV customers should be targeted with loyalty campaigns.
"""
    )