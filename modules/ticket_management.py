from modules.database.db_manager import get_connection


def create_ticket(
    requester,
    title,
    description,
    category,
    assigned_team
):
    """Save a new IT support ticket."""

    connection = get_connection()

    connection.execute(
        """
        INSERT INTO tickets (
            requester,
            title,
            description,
            category,
            assigned_team
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            requester,
            title,
            description,
            category,
            assigned_team
        )
    )

    connection.commit()
    connection.close()


def get_all_tickets():
    """Retrieve all support tickets."""

    connection = get_connection()

    tickets = connection.execute(
        "SELECT * FROM tickets ORDER BY created_at DESC"
    ).fetchall()

    connection.close()

    return tickets


def get_ticket_counts():
    """Calculate dashboard statistics."""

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
