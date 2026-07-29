import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(__file__), "resume.db")


def get_connection():
    return sqlite3.connect(DATABASE)


def create_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS candidates(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,
        email TEXT,
        phone TEXT,
        skills TEXT,
        role TEXT,
        ats_score INTEGER,
        filename TEXT,
        upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def insert_candidate(name, email, phone, skills, role, ats_score, filename):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO candidates
        (name,email,phone,skills,role,ats_score,filename)
        VALUES(?,?,?,?,?,?,?)
    """,
    (
        name,
        email,
        phone,
        skills,
        role,
        ats_score,
        filename
    ))

    conn.commit()
    conn.close()


def get_all_candidates():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM candidates
        ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data
# ===================================================
# Dashboard Statistics
# ===================================================

def total_candidates():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM candidates")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def average_score():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(ats_score) FROM candidates")

    avg = cursor.fetchone()[0]

    conn.close()

    if avg is None:
        return 0

    return round(avg, 1)


def shortlisted():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM candidates WHERE ats_score >= 70"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total
# ===================================================
# Dashboard Statistics
# ===================================================

def total_candidates():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM candidates")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def average_score():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(ats_score) FROM candidates")

    avg = cursor.fetchone()[0]

    conn.close()

    if avg is None:
        return 0

    return round(avg, 1)


def shortlisted():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM candidates WHERE ats_score >= 70"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total


# ===================================================
# Dashboard Statistics
# ===================================================

def total_candidates():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM candidates")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def average_score():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(ats_score) FROM candidates")

    avg = cursor.fetchone()[0]

    conn.close()

    if avg is None:
        return 0

    return round(avg, 1)


def shortlisted():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM candidates WHERE ats_score >= 70"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total






# ===================================================
# Dashboard Statistics
# ===================================================

def total_candidates():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM candidates")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def average_score():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("SELECT AVG(ats_score) FROM candidates")

    avg = cursor.fetchone()[0]

    conn.close()

    if avg is None:
        return 0

    return round(avg)


def shortlisted():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM candidates WHERE ats_score >= 70"
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count


def rejected():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM candidates WHERE ats_score < 70"
    )

    count = cursor.fetchone()[0]

    conn.close()

    return count
def delete_candidate(candidate_id):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM candidates WHERE id=?",
        (candidate_id,)
    )

    conn.commit()
    conn.close()