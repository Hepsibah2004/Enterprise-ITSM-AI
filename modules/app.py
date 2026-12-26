import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Enterprise ITSM AI",
    page_icon="🤖",
    layout="wide"
)

# Application title
st.title("Enterprise ITSM AI Platform")

st.subheader(
    "AI-Powered IT Service Management and Incident Intelligence"
)

st.markdown("---")

# Welcome section
st.header("Welcome to Enterprise ITSM")

st.write(
    "Manage IT support tickets, analyze incidents, "
    "and use AI to improve IT support operations."
)

# Dashboard metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Tickets", 0)
col2.metric("Open Tickets", 0)
col3.metric("Resolved Tickets", 0)
col4.metric("Critical Tickets", 0)

st.markdown("---")

st.info(
    "The Enterprise ITSM AI Platform is under development."
)

st.caption("Portfolio Project | AI + Python + IT Operations")
