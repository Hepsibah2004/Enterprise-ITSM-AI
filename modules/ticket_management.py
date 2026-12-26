from database.db_manager import get_connection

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

    connection = get_connection()

    sla_hours = SLA_HOURS.get(priority, 24)

    deadline = datetime.now() + timedelta(hours=sla_hours)

    connection.execute(
        """
        INSERT INTO tickets (
            requester,
            title,
            description,
            category,
            priority,
            assigned_team,
            sla_deadline
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            requester,
            title,
            description,
            category,
            priority,
            assigned_team,
            deadline.strftime("%Y-%m-%d %H:%M:%S")
        )
    )

    connection.commit()
    connection.close()


def get_all_tickets():

    connection = get_connection()

    tickets = connection.execute(
        """
        SELECT *
        FROM tickets
        ORDER BY created_at DESC
        """
    ).fetchall()

    connection.close()

    return tickets


def get_ticket_by_id(ticket_id):

    connection = get_connection()

    ticket = connection.execute(
        "SELECT * FROM tickets WHERE ticket_id = ?",
        (ticket_id,)
    ).fetchone()

    connection.close()

    return ticket


def update_ticket_status(ticket_id, status, resolution=None):

    connection = get_connection()

    resolved_at = None

    if status == "Resolved":
        resolved_at = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    connection.execute(
        """
        UPDATE tickets
        SET status = ?,
            resolution = ?,
            resolved_at = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE ticket_id = ?
        """,
        (status, resolution, resolved_at, ticket_id)
    )

    connection.commit()
    connection.close()


def update_ticket_assignment(ticket_id, assigned_team):

    connection = get_connection()

    connection.execute(
        """
        UPDATE tickets
        SET assigned_team = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE ticket_id = ?
        """,
        (assigned_team, ticket_id)
    )

    connection.commit()
    connection.close()


def update_ticket_priority(ticket_id, priority):

    connection = get_connection()

    sla_hours = SLA_HOURS.get(priority, 24)

    deadline = datetime.now() + timedelta(hours=sla_hours)

    connection.execute(
        """
        UPDATE tickets
        SET priority = ?,
            sla_deadline = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE ticket_id = ?
        """,
        (
            priority,
            deadline.strftime("%Y-%m-%d %H:%M:%S"),
            ticket_id
        )
    )

    connection.commit()
    connection.close()


def get_ticket_counts():

    connection = get_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM tickets"
    ).fetchone()[0]

    open_tickets = connection.execute(
        "SELECT COUNT(*) FROM tickets WHERE status = 'Open'"
    ).fetchone()[0]

    resolved = connection.execute(
        "SELECT COUNT(*) FROM tickets WHERE status = 'Resolved'"
    ).fetchone()[0]

    critical = connection.execute(
        "SELECT COUNT(*) FROM tickets WHERE priority = 'Critical'"
    ).fetchone()[0]

    connection.close()

    return total, open_tickets, resolved, critical


def get_sla_status():

    connection = get_connection()

    tickets = connection.execute(
        """
        SELECT ticket_id, title, priority, status, sla_deadline
        FROM tickets
        WHERE status != 'Resolved'
        """
    ).fetchall()

    connection.close()

    results = []

    now = datetime.now()

    for ticket in tickets:

        deadline = ticket["sla_deadline"]

        if deadline:

            deadline = datetime.fromisoformat(deadline)

            if now > deadline:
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
