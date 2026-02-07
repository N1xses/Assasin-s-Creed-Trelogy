import sqlite3

DB_NAME = "assassins_creed.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as db:
        db.execute("""
        CREATE TABLE IF NOT EXISTS sections (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            slug TEXT UNIQUE NOT NULL
        )
        """)

        db.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            image TEXT,
            section_id INTEGER,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (section_id) REFERENCES sections(id)
        )
        """)


def get_assassins_sections():
    with get_db() as db:
        return db.execute("SELECT * FROM sections").fetchall()


def get_assassins_by_slug(section_slug):
    with get_db() as db:
        return db.execute(
            "SELECT * FROM sections WHERE slug = ?",
            (section_slug,)
        ).fetchone()


def get_assassins_by_id(section_id):
    with get_db() as db:
        return db.execute(
            "SELECT * FROM sections WHERE id = ?",
            (section_id,)
        ).fetchone()


def get_sections_posts(section_id):
    with get_db() as db:
        return db.execute("""
            SELECT * FROM posts
            WHERE section_id = ?
            ORDER BY created_at DESC
        """, (section_id,)).fetchall()


def create_new_post(text, image, section_id):
    with get_db() as db:
        db.execute("""
            INSERT INTO posts (text, image, section_id)
            VALUES (?, ?, ?)
        """, (text, image, section_id))


if __name__ == "__main__":
    init_db()
    print("БД и таблицы созданы")
