import streamlit as st
import plotly.express as px

from src.metrics import (
    total_revenue,
    total_orders,
    average_order_value,
    revenue_by_day,
    revenue_by_month,
    revenue_by_brand,
    revenue_by_category,
    revenue_by_country,
    revenue_by_device,
    top_products
)


def show(df):

    st.title("💰 Revenue Analytics")

    # ============================
    # KPI Cards
    # ============================

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Revenue",
        f"${total_revenue(df):,.2f}"
    )

    c2.metric(
        "Total Orders",
        f"{total_orders(df):,}"
    )

    c3.metric(
        "Average Order Value",
        f"${average_order_value(df):,.2f}"
    )

    st.divider()

    # ============================
    # Daily Revenue
    # ============================

    daily = revenue_by_day(df)

    fig = px.line(
        daily,
        x="day",
        y="revenue",
        markers=True,
        title="Daily Revenue Trend"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ============================
    # Monthly Revenue
    # ============================

    monthly = revenue_by_month(df)

    fig = px.bar(
        monthly,
        x="month",
        y="revenue",
        text_auto=".2s",
        title="Monthly Revenue"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    left, right = st.columns(2)

    # ============================
    # Brand Revenue
    # ============================

    with left:

        brand = revenue_by_brand(df).head(10)

        fig = px.bar(
            brand,
            x="brand",
            y="revenue",
            color="revenue",
            title="Top 10 Brands"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ============================
    # Category Revenue
    # ============================

    with right:

        category = revenue_by_category(df).head(10)

        fig = px.bar(
            category,
            x="category",
            y="revenue",
            color="revenue",
            title="Top Categories"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    left, right = st.columns(2)

    # ============================
    # Country Revenue
    # ============================

    with left:

        country = revenue_by_country(df)

        fig = px.bar(
            country,
            x="country",
            y="revenue",
            title="Revenue by Country"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ============================
    # Device Revenue
    # ============================

    with right:

        device = revenue_by_device(df)

        fig = px.pie(
            device,
            names="device",
            values="revenue",
            hole=0.45,
            title="Revenue by Device"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    # ============================
    # Top Products
    # ============================

    st.subheader("🏆 Top Products")

    products = top_products(df)

    st.dataframe(
        products,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ============================
    # Revenue Summary
    # ============================

    st.success(
        f"""
### Revenue Insights

- Total Revenue: **${total_revenue(df):,.2f}**
- Total Orders: **{total_orders(df):,}**
- Average Order Value: **${average_order_value(df):,.2f}**
- Top-performing brands and categories are displayed above.
- Use these insights to prioritize inventory, marketing, and pricing decisions.
"""
    )