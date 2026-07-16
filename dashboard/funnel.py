import streamlit as st
import plotly.express as px

from src.metrics import (
    funnel_metrics
)


def show(df):

    st.title("🚀 Launch Funnel Analysis")

    metrics = funnel_metrics(df)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Add To Cart",
        f"{metrics['cart']:,}"
    )

    c2.metric(
        "Checkout",
        f"{metrics['checkout']:,}"
    )

    c3.metric(
        "Purchase",
        f"{metrics['purchase']:,}"
    )

    st.divider()

    funnel_df = {
        "Stage": [
            "Add To Cart",
            "Checkout",
            "Purchase"
        ],
        "Count": [
            metrics["cart"],
            metrics["checkout"],
            metrics["purchase"]
        ]
    }

    fig = px.funnel(
        funnel_df,
        x="Count",
        y="Stage",
        title="Launch Conversion Funnel"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Cart → Checkout",
        f"{metrics['cart_checkout']}%"
    )

    c2.metric(
        "Checkout → Purchase",
        f"{metrics['checkout_purchase']}%"
    )

    c3.metric(
        "Overall Conversion",
        f"{metrics['overall']}%"
    )

    st.divider()

    drop_df = {
        "Stage": [
            "Cart Drop-off",
            "Checkout Drop-off"
        ],
        "Users": [
            metrics["cart_drop"],
            metrics["checkout_drop"]
        ]
    }

    fig = px.bar(
        drop_df,
        x="Stage",
        y="Users",
        text="Users",
        title="Drop-off Analysis"
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    st.subheader("Launch Funnel Summary")

    summary = {
        "Metric": [
            "Add To Cart",
            "Checkout",
            "Purchase",
            "Cart → Checkout %",
            "Checkout → Purchase %",
            "Overall Conversion %",
            "Cart Drop-off",
            "Checkout Drop-off"
        ],
        "Value": [
            metrics["cart"],
            metrics["checkout"],
            metrics["purchase"],
            metrics["cart_checkout"],
            metrics["checkout_purchase"],
            metrics["overall"],
            metrics["cart_drop"],
            metrics["checkout_drop"]
        ]
    }

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        """
        Interpretation

        • High Cart Drop-off → Users are abandoning before checkout.

        • High Checkout Drop-off → Payment or checkout friction.

        • Low Overall Conversion → Investigate UX, pricing,
          product quality, or marketing traffic.
        """
    )