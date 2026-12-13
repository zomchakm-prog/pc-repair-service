from src.database import get_connection


def create_repair_request(customer_id, computer_id, description):
    if not isinstance(description, str) or not description.strip():
        raise ValueError("Опис несправності обов'язковий.")

    with get_connection() as connection:
        customer = connection.execute(
            "SELECT id FROM customers WHERE id = ?",
            (customer_id,)
        ).fetchone()

        if customer is None:
            raise ValueError("Клієнта не знайдено.")

        computer = connection.execute(
            "SELECT id FROM computers WHERE id = ?",
            (computer_id,)
        ).fetchone()

        if computer is None:
            raise ValueError("Комп'ютер не знайдено.")

        cursor = connection.execute(
            """
            INSERT INTO repair_requests
                (customer_id, computer_id, description, status)
            VALUES (?, ?, ?, 'Created')
            """,
            (customer_id, computer_id, description.strip())
        )

        request_id = cursor.lastrowid

        request = connection.execute(
            "SELECT * FROM repair_requests WHERE id = ?",
            (request_id,)
        ).fetchone()

        return dict(request)