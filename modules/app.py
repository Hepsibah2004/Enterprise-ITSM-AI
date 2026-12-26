import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_manager import initialize_database

from ticket_management import (
    create_ticket,
    get_all_tickets,
    get_ticket_counts,
    get_ticket_by_id,
    update_ticket_status,
    update_ticket_assignment,
    update_ticket_priority,
    get_sla_status
)

from classification import classify_ticket
from ai.priority_prediction import predict_priority
from ai.rag_assistant import generate_answer


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Enterprise ITSM AI Platform",
    page_icon="🎫",
    layout="wide"
)

initialize_database()


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def load_ticket_data():
    tickets = get_all_tickets()
    return pd.DataFrame([dict(ticket) for ticket in tickets])


def show_metric_cards():
    total, open_tickets, resolved, critical = get_ticket_counts()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", total)
    col2.metric("Open Tickets", open_tickets)
    col3.metric("Resolved Tickets", resolved)
    col4.metric("Critical Tickets", critical)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🏢 Enterprise ITSM")
st.sidebar.caption("AI-Powered IT Service Management")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview Dashboard",
        "Submit Ticket",
        "Manage Tickets",
        "AI Incident Intelligence",
        "Knowledge Assistant",
        "SLA Monitoring",
        "Reports & Analytics"
    ]
)


# --------------------------------------------------
# OVERVIEW DASHBOARD
# --------------------------------------------------

if page == "Overview Dashboard":

    st.title("📊 Enterprise ITSM Dashboard")

    st.write(
        "Centralized monitoring of IT incidents, "
        "service requests and AI-powered operations."
    )

    show_metric_cards()

    df = load_ticket_data()

    if not df.empty:

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Tickets by Priority")

            priority_data = (
                df["priority"]
                .value_counts()
                .reset_index()
            )

            priority_data.columns = ["Priority", "Count"]

            fig = px.pie(
                priority_data,
                names="Priority",
                values="Count",
                title="Priority Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        with col2:

            st.subheader("Tickets by Status")

            status_data = (
                df["status"]
                .value_counts()
                .reset_index()
            )

            status_data.columns = ["Status", "Count"]

            fig = px.bar(
                status_data,
                x="Status",
                y="Count",
                title="Ticket Status Distribution"
            )

            st.plotly_chart(fig, use_container_width=True)

        st.subheader("Recent Tickets")

        st.dataframe(
            df.head(10),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No tickets available. Submit your first ticket.")


# --------------------------------------------------
# SUBMIT TICKET
# --------------------------------------------------

elif page == "Submit Ticket":

    st.title("🎫 Submit IT Support Ticket")

    st.write(
        "Submit an incident or service request. "
        "AI models will recommend its category, priority "
        "and responsible support team."
    )

    with st.form("ticket_submission_form"):

        requester = st.text_input("Requester Name")

        title = st.text_input("Ticket Title")

        description = st.text_area(
            "Describe the IT issue",
            height=150
        )

        submitted = st.form_submit_button("Analyze and Submit Ticket")

    if submitted:

        if not requester.strip() or not title.strip() or not description.strip():

            st.error("Please complete all fields.")

        else:

            with st.spinner("AI is analyzing the incident..."):

                category, category_confidence, assigned_team = (
                    classify_ticket(description)
                )

                priority, priority_confidence = (
                    predict_priority(description)
                )

            st.subheader("AI Assessment")

            col1, col2 = st.columns(2)

            col1.metric("Predicted Category", category)
            col2.metric("Predicted Priority", priority)

            col1.metric(
                "Category Model Confidence",
                f"{category_confidence:.2f}%"
            )

            col2.metric(
                "Priority Model Confidence",
                f"{priority_confidence:.2f}%"
            )

            st.info(f"Recommended Team: {assigned_team}")

            st.caption(
                "AI predictions are recommendations, not guaranteed "
                "correct classifications. A support employee should "
                "verify them."
            )

            create_ticket(
                requester=requester.strip(),
                title=title.strip(),
                description=description.strip(),
                category=category,
                assigned_team=assigned_team,
                priority=priority
            )

            st.success("Ticket submitted successfully!")

            st.rerun()


# --------------------------------------------------
# MANAGE TICKETS
# --------------------------------------------------

elif page == "Manage Tickets":

    st.title("🛠️ Ticket Management")

    df = load_ticket_data()

    if df.empty:

        st.info("There are no tickets to manage.")

    else:

        st.subheader("All Tickets")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Update an Existing Ticket")

        ticket_ids = df["ticket_id"].tolist()

        selected_id = st.selectbox(
            "Select Ticket ID",
            ticket_ids
        )

        ticket = get_ticket_by_id(selected_id)

        if ticket:

            st.write(f"**Title:** {ticket['title']}")
            st.write(f"**Current Status:** {ticket['status']}")
            st.write(f"**Current Priority:** {ticket['priority']}")
            st.write(f"**Assigned Team:** {ticket['assigned_team']}")

            with st.form("ticket_update_form"):

                new_status = st.selectbox(
                    "Update Status",
                    ["Open", "In Progress", "Resolved"]
                )

                new_priority = st.selectbox(
                    "Update Priority",
                    ["Critical", "High", "Medium", "Low"],
                    index=[
                        "Critical", "High", "Medium", "Low"
                    ].index(ticket["priority"])
                    if ticket["priority"] in [
                        "Critical", "High", "Medium", "Low"
                    ]
                    else 2
                )

                new_team = st.text_input(
                    "Assigned Team",
                    value=ticket["assigned_team"] or ""
                )

                resolution = st.text_area(
                    "Resolution Notes (required when resolving)"
                )

                update_button = st.form_submit_button(
                    "Save Ticket Changes"
                )

            if update_button:

                if not new_team.strip():

                    st.error("Assigned team cannot be empty.")

                elif new_status == "Resolved" and not resolution.strip():

                    st.error(
                        "Please enter resolution notes before resolving."
                    )

                else:

                    update_ticket_status(
                        selected_id,
                        new_status,
                        resolution.strip() if new_status == "Resolved" else None
                    )

                    update_ticket_priority(
                        selected_id,
                        new_priority
                    )

                    update_ticket_assignment(
                        selected_id,
                        new_team.strip()
                    )

                    st.success("Ticket updated successfully!")

                    st.rerun()


# --------------------------------------------------
# AI INCIDENT INTELLIGENCE
# --------------------------------------------------

elif page == "AI Incident Intelligence":

    st.title("🤖 AI Incident Intelligence")

    st.write(
        "Analyze an IT incident using machine learning "
        "classification and priority prediction."
    )

    incident = st.text_area(
        "Enter an IT incident description",
        height=150,
        placeholder="Example: The office network is unavailable..."
    )

    if st.button("Analyze Incident"):

        if incident.strip():

            with st.spinner("Analyzing incident..."):

                category, category_confidence, team = (
                    classify_ticket(incident)
                )

                priority, priority_confidence = (
                    predict_priority(incident)
                )

            st.subheader("Incident Analysis")

            col1, col2 = st.columns(2)

            col1.metric("Incident Category", category)
            col2.metric("Predicted Priority", priority)

            col1.metric(
                "Category Confidence",
                f"{category_confidence:.2f}%"
            )

            col2.metric(
                "Priority Confidence",
                f"{priority_confidence:.2f}%"
            )

            st.info(f"Recommended Support Team: {team}")

            st.warning(
                "These predictions come from models trained on "
                "a small synthetic dataset. Verify recommendations "
                "before using them for operational decisions."
            )

        else:

            st.warning("Please enter an incident description.")


# --------------------------------------------------
# KNOWLEDGE ASSISTANT
# --------------------------------------------------

elif page == "Knowledge Assistant":

    st.title("📚 Enterprise IT Knowledge Assistant")

    st.write(
        "Ask questions about IT troubleshooting and support. "
        "The assistant searches the knowledge base and uses an "
        "LLM to generate an answer."
    )

    question = st.text_input(
        "Enter your IT support question",
        placeholder="Example: How do I troubleshoot WiFi problems?"
    )

    if st.button("Get Answer"):

        if question.strip():

            try:

                with st.spinner(
                    "Searching knowledge base and generating answer..."
                ):

                    answer, sources = generate_answer(question.strip())

                st.subheader("AI Answer")

                st.write(answer)

                if sources:

                    st.subheader("Knowledge Sources")

                    for source in sources:

                        st.write(f"- {source}")

            except Exception as error:

                st.error(
                    "The Knowledge Assistant encountered an error."
                )

                st.caption(str(error))

        else:

            st.warning("Please enter a question.")


# --------------------------------------------------
# SLA MONITORING
# --------------------------------------------------

elif page == "SLA Monitoring":

    st.title("⏱️ Service Level Agreement Monitoring")

    st.write(
        "Monitor ticket deadlines and identify SLA breaches."
    )

    sla_results = get_sla_status()

    if sla_results:

        sla_df = pd.DataFrame(sla_results)

        breached = len(
            sla_df[sla_df["SLA Status"] == "Breached"]
        )

        within_sla = len(
            sla_df[sla_df["SLA Status"] == "Within SLA"]
        )

        col1, col2 = st.columns(2)

        col1.metric("SLA Breaches", breached)
        col2.metric("Within SLA", within_sla)

        st.subheader("SLA Status Details")

        st.dataframe(
            sla_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No active tickets are available for SLA monitoring.")


# --------------------------------------------------
# REPORTS AND ANALYTICS
# --------------------------------------------------

elif page == "Reports & Analytics":

    st.title("📈 Reports & Analytics")

    df = load_ticket_data()

    if df.empty:

        st.info("No ticket data is available for reporting.")

    else:

        st.subheader("Ticket Data")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Category Analysis")

        category_data = (
            df["category"]
            .value_counts()
            .reset_index()
        )

        category_data.columns = ["Category", "Count"]

        fig = px.bar(
            category_data,
            x="Category",
            y="Count",
            title="Tickets by Category"
        )

        st.plotly_chart(fig, use_container_width=True)

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Ticket Report (CSV)",
            data=csv_data,
            file_name="enterprise_itsm_ticket_report.csv",
            mime="text/csv"
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "Enterprise ITSM AI Platform | Educational Portfolio Project"
)
