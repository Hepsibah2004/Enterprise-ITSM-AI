from database.db_manager import get_supabase_client
from datetime import datetime, timedelta


# SLA hours based on priority
SLA_HOURS = {
    "Critical": 4,
    "High": 8,
    "Medium": 24,
    "Low": 72
}


def create_ticket(
    requester,
    title,
    description,
    category,
    assigned_team,
    priority="Medium"
):

    client = get_supabase_client()

    sla_hours = SLA_HOURS.get(priority, 24)
    deadline = datetime.now() + timedelta(hours=sla_hours)

    client.table("tickets").insert({
        "requester": requester,
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "assigned_team": assigned_team,
        "sla_deadline": deadline.isoformat()
    }).execute()


def get_all_tickets():

    client = get_supabase_client()

    response = (
        client.table("tickets")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )

    return response.data


def get_ticket_by_id(ticket_id):

    client = get_supabase_client()

    response = (
        client.table("tickets")
        .select("*")
        .eq("ticket_id", ticket_id)
        .limit(1)
        .execute()
    )

    return response.data[0] if response.data else None


def update_ticket_status(ticket_id, status, resolution=None):

    client = get_supabase_client()

    resolved_at = None

    if status == "Resolved":
        resolved_at = datetime.now().isoformat()

    client.table("tickets").update({
        "status": status,
        "resolution": resolution,
        "resolved_at": resolved_at,
        "updated_at": datetime.now().isoformat()
    }).eq("ticket_id", ticket_id).execute()


def update_ticket_assignment(ticket_id, assigned_team):

    client = get_supabase_client()

    client.table("tickets").update({
        "assigned_team": assigned_team,
        "updated_at": datetime.now().isoformat()
    }).eq("ticket_id", ticket_id).execute()


def update_ticket_priority(ticket_id, priority):

    client = get_supabase_client()

    sla_hours = SLA_HOURS.get(priority, 24)
    deadline = datetime.now() + timedelta(hours=sla_hours)

    client.table("tickets").update({
        "priority": priority,
        "sla_deadline": deadline.isoformat(),
        "updated_at": datetime.now().isoformat()
    }).eq("ticket_id", ticket_id).execute()


def get_ticket_counts():

    tickets = get_all_tickets()

    total = len(tickets)

    open_tickets = sum(
        1 for ticket in tickets
        if ticket["status"] == "Open"
    )

    resolved = sum(
        1 for ticket in tickets
        if ticket["status"] == "Resolved"
    )

    critical = sum(
        1 for ticket in tickets
        if ticket["priority"] == "Critical"
    )

    return total, open_tickets, resolved, critical


def get_sla_status():

    tickets = get_all_tickets()

    results = []

    now = datetime.now()

    for ticket in tickets:

        if ticket["status"] == "Resolved":
            continue

        deadline = ticket["sla_deadline"]

        if deadline:

            deadline = datetime.fromisoformat(
                deadline.replace("Z", "+00:00")
            )

            if deadline.tzinfo:
                from datetime import timezone
                current_time = datetime.now(timezone.utc)
            else:
                current_time = now

            if current_time > deadline:
                status = "Breached"
            else:
                status = "Within SLA"

        else:
            status = "No Deadline"

        results.append({
            "Ticket ID": ticket["ticket_id"],
            "Title": ticket["title"],
            "Priority": ticket["priority"],
            "SLA Status": status
        })

    return results
