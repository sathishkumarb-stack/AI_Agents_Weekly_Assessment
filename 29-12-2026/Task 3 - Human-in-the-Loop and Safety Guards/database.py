import sqlite3

DB_NAME = "safety.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS pending_actions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id TEXT NOT NULL,
            user_id TEXT NOT NULL,
            tool_name TEXT NOT NULL,
            amount REAL,
            status TEXT DEFAULT 'PENDING'
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS agent_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def create_pending_action(run_id, user_id, tool_name, amount):
    conn = get_connection()

    cursor = conn.execute("""
        INSERT INTO pending_actions
        (run_id, user_id, tool_name, amount)
        VALUES (?, ?, ?, ?)
    """, (run_id, user_id, tool_name, amount))

    conn.commit()
    action_id = cursor.lastrowid
    conn.close()

    return action_id


def get_pending_actions():
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM pending_actions ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return [dict(row) for row in rows]


def get_action(action_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM pending_actions WHERE id = ?",
        (action_id,)
    ).fetchone()
    conn.close()

    return dict(row) if row else None


def update_action(action_id, status):
    conn = get_connection()
    conn.execute(
        "UPDATE pending_actions SET status = ? WHERE id = ?",
        (status, action_id)
    )
    conn.commit()
    conn.close()


def record_run(user_id, timestamp):
    conn = get_connection()
    conn.execute(
        "INSERT INTO agent_runs (user_id, created_at) VALUES (?, ?)",
        (user_id, timestamp)
    )
    conn.commit()
    conn.close()


def count_recent_runs(user_id, cutoff):
    conn = get_connection()
    result = conn.execute("""
        SELECT COUNT(*) AS total
        FROM agent_runs
        WHERE user_id = ? AND created_at > ?
    """, (user_id, cutoff)).fetchone()
    conn.close()

    return result["total"]
