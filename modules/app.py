import streamlit as st
import pandas as pd
import plotly.express as px

from database.db_manager import initialize_database

from ticket_management import (
    create_ticket,
    get_all_tickets,
    get_ticket_counts,
    update_ticket_status,
    update_ticket_assignment,
    update_ticket_priority,
    get_sla_status
)

from classification import classify_ticket

from ai.priority_prediction import predict_priority


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Enterprise ITSM AI",
    page_icon="🤖",
    layout="wide"
)

initialize_database()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("Enterprise ITSM AI")

st.sidebar.caption("IT Service Management Platform")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview Dashboard",
        "Submit Ticket",
        "Manage Tickets",
        "AI Incident Intelligence",
        "SLA Monitoring",
        "Reports & Analytics"
    ]
)


# --------------------------------------------------
# GET TICKET DATA
# --------------------------------------------------

tickets = get_all_tickets()

ticket_data = [dict(ticket) for ticket in tickets]

df = pd.DataFrame(ticket_data)


# --------------------------------------------------
# OVERVIEW DASHBOARD
# --------------------------------------------------

if page == "Overview Dashboard":

    st.title("IT Operations Dashboard")

    st.caption(
        "Enterprise IT Service Management and Incident Intelligence"
    )

    total, opened, resolved, critical = get_ticket_counts()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", total)
    col2.metric("Open Tickets", opened)
    col3.metric("Resolved Tickets", resolved)
    col4.metric("Critical Tickets", critical)

    st.divider()

    st.subheader("Recent IT Support Tickets")

    if not df.empty:

        st.dataframe(
            df,
            use_container_width=True
        )

    else:

        st.info("No tickets available yet.")

    if not df.empty:

        st.subheader("Tickets by Category")

        category_data = df["category"].value_counts().reset_index()

        category_data.columns = ["Category", "Tickets"]

        fig = px.pie(
            category_data,
            names="Category",
            values="Tickets",
            title="Ticket Category Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# SUBMIT TICKET
# --------------------------------------------------

elif page == "Submit Ticket":

    st.title("Submit IT Support Ticket")

    st.write(
        "Submit an IT issue for automatic AI classification "
        "and priority assessment."
    )

    with st.form("ticket_submission"):

        requester = st.text_input("Employee Name")

        title = st.text_input("Issue Title")

        description = st.text_area(
            "Describe your IT issue"
        )

        submitted = st.form_submit_button(
            "Analyze and Submit Ticket"
        )

        if submitted:

            if requester.strip() and title.strip() and description.strip():

                category, category_confidence, assigned_team = (
                    classify_ticket(description)
                )

                priority, priority_confidence = (
                    predict_priority(description)
                )

                create_ticket(
                    requester,
                    title,
                    description,
                    category,
                    assigned_team,
                    priority
                )

                st.success("Ticket submitted successfully!")

                st.subheader("AI Assessment")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Predicted Category",
                    category
                )

                col2.metric(
                    "Predicted Priority",
                    priority
                )

                st.write(
                    f"Category model confidence: "
                    f"{category_confidence:.2f}%"
                )

                st.write(
                    f"Priority model confidence: "
                    f"{priority_confidence:.2f}%"
                )

                st.info(
                    f"Recommended Team: {assigned_team}"
                )

                st.warning(
                    "AI predictions are recommendations. "
                    "A support employee should verify them."
                )

            else:

                st.error("Please complete all fields.")


# --------------------------------------------------
# MANAGE TICKETS
# --------------------------------------------------

elif page == "Manage Tickets":

    st.title("Ticket Management")

    if df.empty:

        st.info("No tickets available.")

    else:

        st.dataframe(
            df,
            use_container_width=True
        )

        ticket_ids = df["ticket_id"].tolist()

        selected_id = st.selectbox(
            "Select Ticket ID",
            ticket_ids
        )

        st.subheader("Update Ticket")

        with st.form("update_ticket"):

            new_status = st.selectbox(
                "Ticket Status",
                ["Open", "In Progress", "Resolved"]
            )

            new_priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High", "Critical"]
            )

            new_team = st.selectbox(
                "Assigned Team",
                [
                    "Network Support Team",
                    "Hardware Support Team",
                    "Application Support Team",
                    "IT Access Management Team"
                ]
            )

            resolution = st.text_area(
                "Resolution Notes"
            )

            update_button = st.form_submit_button(
                "Save Changes"
            )

            if update_button:

                update_ticket_status(
                    selected_id,
                    new_status,
                    resolution if new_status == "Resolved" else None
                )

                update_ticket_priority(
                    selected_id,
                    new_priority
                )

                update_ticket_assignment(
                    selected_id,
                    new_team
                )

                st.success("Ticket updated successfully!")

                st.rerun()


# --------------------------------------------------
# AI INCIDENT INTELLIGENCE
# --------------------------------------------------

elif page == "AI Incident Intelligence":

    st.title("AI Incident Intelligence")

    st.write(
        "Analyze IT incidents using machine learning models."
    )

    incident = st.text_area(
        "Enter an IT incident description"
    )

    if st.button("Analyze Incident"):

        if incident.strip():

            category, category_confidence, team = (
                classify_ticket(incident)
            )

            priority, priority_confidence = (
                predict_priority(incident)
            )

            st.subheader("Incident Analysis")

            st.write("Predicted Category:", category)

            st.write("Predicted Priority:", priority)

            st.write("Recommended Team:", team)

            st.write(
                f"Category Confidence: {category_confidence:.2f}%"
            )

            st.write(
                f"Priority Confidence: {priority_confidence:.2f}%"
            )

            st.warning(
                "These are experimental model predictions "
                "based on synthetic training examples."
            )

        else:

            st.error("Enter an incident description first.")


# --------------------------------------------------
# SLA MONITORING
# --------------------------------------------------

elif page == "SLA Monitoring":

    st.title("SLA Monitoring")

    sla_results = get_sla_status()

    if sla_results:

        sla_df = pd.DataFrame(sla_results)

        st.dataframe(
            sla_df,
            use_container_width=True
        )

        breached = len(
            sla_df[sla_df["SLA Status"] == "Breached"]
        )

        within_sla = len(
            sla_df[sla_df["SLA Status"] == "Within SLA"]
        )

        col1, col2 = st.columns(2)

        col1.metric("SLA Breaches", breached)

        col2.metric("Within SLA", within_sla)

    else:

        st.info("No active tickets to monitor.")


# --------------------------------------------------
# REPORTS AND ANALYTICS
# --------------------------------------------------

elif page == "Reports & Analytics":

    st.title("Reports & Analytics")

    if df.empty:

        st.info("No ticket data available for reporting.")

    else:

        st.subheader("Ticket Statistics")

        st.write("Total tickets:", len(df))

        if "priority" in df.columns:

            priority_data = (
                df["priority"]
                .value_counts()
                .reset_index()
            )

            priority_data.columns = ["Priority", "Tickets"]

            fig = px.bar(
                priority_data,
                x="Priority",
                y="Tickets",
                title="Tickets by Priority"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if "status" in df.columns:

            status_data = (
                df["status"]
                .value_counts()
                .reset_index()
            )

            status_data.columns = ["Status", "Tickets"]

            fig = px.pie(
                status_data,
                names="Status",
                values="Tickets",
                title="Ticket Status Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Ticket Report (CSV)",
            data=csv_data,
            file_name="itsm_ticket_report.csv",
            mime="text/csv"
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "Portfolio Project | Python | ML | SQLite | Streamlit"
)
