import streamlit as st
import plotly.express as px

from src.metrics import (
    total_revenue,
    total_orders,
    total_users,
    total_sessions,
    average_order_value,
    conversion_rate,
    revenue_by_day,
    revenue_by_brand,
    revenue_by_category,
    revenue_by_country,
    revenue_by_device,
    funnel_metrics
)


def show(df):

    st.title("📊 Executive Overview")

    st.sidebar.header("Dashboard Filters")

    countries = sorted(df["country"].dropna().unique())
    devices = sorted(df["device"].dropna().unique())

    selected_country = st.sidebar.selectbox(
        "Country",
        ["All"] + list(countries)
    )

    selected_device = st.sidebar.selectbox(
        "Device",
        ["All"] + list(devices)
    )

    filtered = df.copy()

    if selected_country != "All":
        filtered = filtered[
            filtered["country"] == selected_country
        ]

    if selected_device != "All":
        filtered = filtered[
            filtered["device"] == selected_device
        ]

    st.subheader("Executive KPIs")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Revenue",
        f"${total_revenue(filtered):,.2f}"
    )

    c2.metric(
        "Orders",
        total_orders(filtered)
    )

    c3.metric(
        "Users",
        total_users(filtered)
    )

    c4, c5, c6 = st.columns(3)

    c4.metric(
        "Sessions",
        total_sessions(filtered)
    )

    c5.metric(
        "Conversion",
        f"{conversion_rate(filtered)}%"
    )

    c6.metric(
        "Average Order Value",
        f"${average_order_value(filtered):,.2f}"
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        revenue = revenue_by_day(filtered)

        fig = px.line(
            revenue,
            x="day",
            y="revenue",
            markers=True,
            title="Daily Revenue"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        funnel = funnel_metrics(filtered)

        funnel_df = {
            "Stage": [
                "Add To Cart",
                "Checkout",
                "Purchase"
            ],
            "Count": [
                funnel["cart"],
                funnel["checkout"],
                funnel["purchase"]
            ]
        }

        fig = px.funnel(
            funnel_df,
            x="Count",
            y="Stage",
            title="Launch Funnel"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    left, right = st.columns(2)

    with left:

        brand = revenue_by_brand(filtered).head(10)

        fig = px.bar(
            brand,
            x="brand",
            y="revenue",
            title="Top Brands"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        category = revenue_by_category(filtered).head(10)

        fig = px.bar(
            category,
            x="category",
            y="revenue",
            title="Top Categories"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    left, right = st.columns(2)

    with left:

        country = revenue_by_country(filtered)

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

    with right:

        device = revenue_by_device(filtered)

        fig = px.pie(
            device,
            names="device",
            values="revenue",
            title="Revenue by Device"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("Dataset Preview")

    st.dataframe(
        filtered.head(20),
        use_container_width=True
    )