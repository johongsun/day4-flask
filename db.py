import sqlite3


DB_PATH = "board.db"


def get_connection(db_path=None):
    conn = sqlite3.connect(db_path or DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path=None):
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now','localtime'))
            )
            """
        )
        conn.commit()


def create_post(title, content, db_path=None):
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "INSERT INTO posts (title, content) VALUES (?, ?)",
            (title, content),
        )
        conn.commit()
        return cursor.lastrowid


def get_posts(db_path=None):
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "SELECT id, title, content, created_at FROM posts ORDER BY id DESC"
        )
        return cursor.fetchall()


def get_post(post_id, db_path=None):
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "SELECT id, title, content, created_at FROM posts WHERE id = ?",
            (post_id,),
        )
        return cursor.fetchone()


def update_post(post_id, title, content, db_path=None):
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "UPDATE posts SET title = ?, content = ? WHERE id = ?",
            (title, content, post_id),
        )
        conn.commit()
        return cursor.rowcount


def delete_post(post_id, db_path=None):
    with get_connection(db_path) as conn:
        cursor = conn.execute("DELETE FROM posts WHERE id = ?", (post_id,))
        conn.commit()
        return cursor.rowcount
