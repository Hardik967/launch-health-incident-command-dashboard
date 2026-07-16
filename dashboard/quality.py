import streamlit as st
import plotly.express as px

from src.metrics import (
    quality_metrics,
    event_distribution,
    country_distribution,
    device_distribution
)


def show(df):

    st.title("✅ Product & Event Quality Dashboard")

    quality = quality_metrics(df)

    c1, c2 = st.columns(2)

    c1.metric(
        "Cart Abandonment",
        f"{quality['cart_abandonment']}%"
    )

    c2.metric(
        "Checkout Abandonment",
        f"{quality['checkout_abandonment']}%"
    )

    st.divider()

    st.subheader("Event Distribution")

    events = event_distribution(df)

    fig = px.pie(
        events,
        names="type",
        values="Events",
        hole=0.45,
        title="Platform Event Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        countries = country_distribution(df)

        fig = px.bar(
            countries,
            x="country",
            y="Revenue",
            color="Revenue",
            title="Revenue by Country"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        devices = device_distribution(df)

        fig = px.bar(
            devices,
            x="device",
            y="Revenue",
            color="Revenue",
            title="Revenue by Device"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            countries,
            x="country",
            y="Users",
            title="Users by Country"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with right:

        fig = px.bar(
            devices,
            x="device",
            y="Users",
            title="Users by Device"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.divider()

    st.subheader("Country Performance")

    st.dataframe(
        countries,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Device Performance")

    st.dataframe(
        devices,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        """
### Quality Insights

• High cart abandonment indicates users leave before checkout.

• High checkout abandonment indicates payment or checkout friction.

• Country performance highlights regional opportunities.

• Device analysis helps optimize mobile and desktop experiences.

• Event distribution validates the customer journey across funnel stages.
"""
    )