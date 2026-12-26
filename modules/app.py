import streamlit as st
import pandas as pd

from modules.database.db_manager import initialize_database

from modules.ticket_management import (
    create_ticket,
    get_all_tickets,
    get_ticket_counts
)

from modules.classification import classify_ticket


# Page configuration
st.set_page_config(
    page_title="Enterprise ITSM AI",
    page_icon="🤖",
    layout="wide"
)


# Initialize database
initialize_database()


# Application heading
st.title("Enterprise ITSM AI Platform")

st.subheader(
    "AI-Powered Enterprise IT Service Management "
    "and Incident Intelligence"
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


# Ticket submission
st.header("Submit an IT Support Ticket")

with st.form("ticket_form"):

    requester = st.text_input("Employee Name")

    title = st.text_input("Issue Title")

    description = st.text_area(
        "Describe your IT issue"
    )

    submitted = st.form_submit_button("Submit Ticket")


    if submitted:

        if (
            requester.strip()
            and title.strip()
            and description.strip()
        ):

            # Use the ML model to classify the ticket
            category, confidence, assigned_team = (
                classify_ticket(description)
            )

            # Save the ticket
            create_ticket(
                requester,
                title,
                description,
                category,
                assigned_team
            )

            st.success("Ticket submitted successfully!")

            st.info(f"AI Predicted Category: {category}")

            st.info(f"Recommended Team: {assigned_team}")

            st.write(
                f"Model confidence: {confidence:.2f}%"
            )

            st.rerun()

        else:

            st.error("Please complete all three fields.")


st.markdown("---")


# Display tickets
st.header("All Support Tickets")

tickets = get_all_tickets()

if tickets:

    ticket_data = [
        dict(ticket) for ticket in tickets
    ]

    df = pd.DataFrame(ticket_data)

    st.dataframe(
        df,
        use_container_width=True
    )

else:

    st.info("No support tickets have been submitted yet.")


st.markdown("---")

st.caption(
    "Portfolio Project | Python | Streamlit | "
    "SQLite | Machine Learning"
)
