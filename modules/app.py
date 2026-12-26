import streamlit as st
import pandas as pd

from database.db_manager import initialize_database
from modules.ticket_management import (
    create_ticket,
    get_all_tickets,
    get_ticket_counts
)

# Configure the page
st.set_page_config(
    page_title="Enterprise ITSM AI",
    page_icon="🤖",
    layout="wide"
)

# Create the database and tickets table
initialize_database()

# Application heading
st.title("Enterprise ITSM AI Platform")

st.subheader(
    "AI-Powered IT Service Management and Incident Intelligence"
)

st.markdown("---")

# Dashboard
st.header("IT Operations Dashboard")

total, open_tickets, resolved, critical = get_ticket_counts()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Tickets", total)
col2.metric("Open Tickets", open_tickets)
col3.metric("Resolved Tickets", resolved)
col4.metric("Critical Tickets", critical)

st.markdown("---")

# Ticket submission form
st.header("Submit an IT Support Ticket")

with st.form("ticket_form"):

    requester = st.text_input("Employee Name")

    title = st.text_input("Issue Title")

    description = st.text_area("Describe the IT issue")

    submitted = st.form_submit_button("Submit Ticket")

    if submitted:

        if requester.strip() and title.strip() and description.strip():

            create_ticket(requester, title, description)

            st.success("Your support ticket was submitted successfully!")

            st.rerun()

        else:
            st.error("Please complete all three fields.")

st.markdown("---")

# Display submitted tickets
st.header("All Support Tickets")

tickets = get_all_tickets()

if tickets:

    ticket_data = [dict(ticket) for ticket in tickets]

    df = pd.DataFrame(ticket_data)

    st.dataframe(df, use_container_width=True)

else:

    st.info("No support tickets have been submitted yet.")

st.markdown("---")

st.caption("Portfolio Project | Python | Streamlit | SQLite | AI")
