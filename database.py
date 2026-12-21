import sqlite3

DB_NAME = "/app/data/university.db"


def connect():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            title TEXT NOT NULL,
            deadline TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lessons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            day TEXT NOT NULL,
            subject TEXT NOT NULL,
            time TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exams (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            subject TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS announcements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# =========================
# Tapşırıqlar
# =========================

def add_task(user_id, title, deadline):
    conn = connect()

    conn.execute(
        """INSERT INTO tasks (user_id, title, deadline)
           VALUES (?, ?, ?)""",
        (user_id, title, deadline)
    )

    conn.commit()
    conn.close()


def get_tasks(user_id):
    conn = connect()

    tasks = conn.execute(
        "SELECT id, title, deadline FROM tasks WHERE user_id = ?",
        (user_id,)
    ).fetchall()

    conn.close()
    return tasks


def delete_task(task_id, user_id):
    conn = connect()

    cursor = conn.execute(
        "DELETE FROM tasks WHERE id = ? AND user_id = ?",
        (task_id, user_id)
    )

    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()

    return deleted


# =========================
# Dərs cədvəli
# =========================

def add_lesson(user_id, day, subject, time):
    conn = connect()

    conn.execute(
        """INSERT INTO lessons (user_id, day, subject, time)
           VALUES (?, ?, ?, ?)""",
        (user_id, day, subject, time)
    )

    conn.commit()
    conn.close()


def get_lessons(user_id):
    conn = connect()

    lessons = conn.execute(
        """SELECT id, day, subject, time FROM lessons
           WHERE user_id = ? ORDER BY id""",
        (user_id,)
    ).fetchall()

    conn.close()
    return lessons


def delete_lesson(lesson_id, user_id):
    conn = connect()

    cursor = conn.execute(
        "DELETE FROM lessons WHERE id = ? AND user_id = ?",
        (lesson_id, user_id)
    )

    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()

    return deleted


# =========================
# İmtahanlar
# =========================

def add_exam(user_id, subject, date, time):
    conn = connect()

    conn.execute(
        """INSERT INTO exams (user_id, subject, date, time)
           VALUES (?, ?, ?, ?)""",
        (user_id, subject, date, time)
    )

    conn.commit()
    conn.close()


def get_exams(user_id):
    conn = connect()

    exams = conn.execute(
        """SELECT id, subject, date, time FROM exams
           WHERE user_id = ? ORDER BY id""",
        (user_id,)
    ).fetchall()

    conn.close()
    return exams


def delete_exam(exam_id, user_id):
    conn = connect()

    cursor = conn.execute(
        "DELETE FROM exams WHERE id = ? AND user_id = ?",
        (exam_id, user_id)
    )

    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()

    return deleted


# =========================
# Elanlar
# =========================

def add_announcement(title, content, created_at):
    conn = connect()

    conn.execute(
        """INSERT INTO announcements (title, content, created_at)
           VALUES (?, ?, ?)""",
        (title, content, created_at)
    )

    conn.commit()
    conn.close()


def get_announcements():
    conn = connect()

    announcements = conn.execute(
        """SELECT id, title, content, created_at
           FROM announcements
           ORDER BY id DESC"""
    ).fetchall()

    conn.close()
    return announcements


def delete_announcement(announcement_id):
    conn = connect()

    cursor = conn.execute(
        "DELETE FROM announcements WHERE id = ?",
        (announcement_id,)
    )

    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()

    return deleted