from app.db.database import get_connection


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id SERIAL PRIMARY KEY,
            title TEXT NOT NULL,
            done BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM tasks")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.executemany(
            """
            INSERT INTO tasks(title, done)
            VALUES (%s, %s)
            """,
            [
                ("Learn FastAPI", False),
                ("Learn SQLite", True),
                ("Build Todo API", False),
            ],
        )

    connection.commit()
    cursor.close()
    connection.close()


def health_check():
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT 1")

        cursor.close()
        connection.close()

        return True

    except Exception:
        return False


def get_all_tasks(search=None, done=None):
    connection = get_connection()
    cursor = connection.cursor()

    query = "SELECT * FROM tasks"
    conditions = []
    params = []

    if search:
        conditions.append("title ILIKE %s")   # ILIKE = case-insensitive in PostgreSQL
        params.append(f"%{search}%")

    if done is not None:
        conditions.append("done = %s")
        params.append(done)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY title ASC"

    cursor.execute(query, params)

    rows = cursor.fetchall()

    cursor.close()
    connection.close()

    return rows


def get_by_id(task_id: int):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id = %s",
        (task_id,)
    )

    row = cursor.fetchone()

    cursor.close()
    connection.close()

    return row


def add_task(title: str, done: bool):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO tasks(title, done)
        VALUES (%s, %s)
        RETURNING *
        """,
        (title, done),
    )

    task = cursor.fetchone()

    connection.commit()

    cursor.close()
    connection.close()

    return task


def update_task(task_id: int, title: str, done: bool):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE tasks
        SET title = %s,
            done = %s,
            updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
        RETURNING *
        """,
        (title, done, task_id),
    )

    updated_task = cursor.fetchone()

    connection.commit()

    cursor.close()
    connection.close()

    return updated_task


def delete_task(task_id: int):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = %s",
        (task_id,),
    )

    deleted = cursor.rowcount

    connection.commit()

    cursor.close()
    connection.close()

    return deleted


def get_stats():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE done = TRUE"
    )
    completed = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE done = FALSE"
    )
    pending = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return {
        "total": total,
        "completed": completed,
        "pending": pending,
    }