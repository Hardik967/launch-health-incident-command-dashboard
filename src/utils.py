import streamlit as st


def metric_card(title, value):

    st.metric(title, value)


def section(title):

    st.markdown(f"## {title}")