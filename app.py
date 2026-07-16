import streamlit as st

from src.loader import load_data, preprocess

from dashboard.executive import show as executive_page
from dashboard.funnel import show as funnel_page
from dashboard.revenue import show as revenue_page
from dashboard.retention import show as retention_page
from dashboard.quality import show as quality_page
from dashboard.incidents import show as incidents_page
from dashboard.problems import show as problems_page
from dashboard.backlog import show as backlog_page

st.set_page_config(
    page_title="Launch Health & Incident Command Dashboard",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Load Data
# -----------------------------

users, items, events = load_data()
df = preprocess(users, items, events)

# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.title("🚀 Launch Health Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "Executive Overview",
        "Launch Funnel",
        "Revenue Analytics",
        "Retention Analytics",
        "Quality Dashboard",
        "Incident Command",
        "Ranked Problems",
        "Phase-3 Backlog"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    """
Data Source

• users.csv

• items.csv

• events1.csv
"""
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "Built using Streamlit + Pandas + Plotly"
)

# -----------------------------
# Routing
# -----------------------------

if page == "Executive Overview":
    executive_page(df)

elif page == "Launch Funnel":
    funnel_page(df)

elif page == "Revenue Analytics":
    revenue_page(df)

elif page == "Retention Analytics":
    retention_page(df)

elif page == "Quality Dashboard":
    quality_page(df)

elif page == "Incident Command":
    incidents_page(df)

elif page == "Ranked Problems":
    problems_page(df)

elif page == "Phase-3 Backlog":
    backlog_page(df)