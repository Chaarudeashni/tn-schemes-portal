
import os
import sqlite3
import bcrypt
import pandas as pd

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schemes.db")

def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def verify_admin(username: str, password: str):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM admins WHERE username = ?", (username,))
        row = cur.fetchone()
        if row is None:
            return None
        if bcrypt.checkpw(password.encode("utf-8"), row["password"].encode("utf-8")):
            return dict(row)
        return None
    finally:
        conn.close()

SCHEME_COLUMNS = [
    "name", "category", "department", "description", "min_age", "max_age",
    "gender", "occupation", "annual_income_limit", "community", "disability",
    "marital_status", "district", "status", "benefits", "documents",
    "deadline", "official_link",
]

def get_all_schemes() -> pd.DataFrame:
    conn = get_connection()
    try:
        return pd.read_sql_query("SELECT * FROM schemes ORDER BY id DESC", conn)
    finally:
        conn.close()

def get_scheme_by_id(scheme_id: int):
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM schemes WHERE id = ?", (scheme_id,))
        row = cur.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()

def add_scheme(data: dict) -> int:
    conn = get_connection()
    try:
        cur = conn.cursor()
        placeholders = ", ".join(["?"] * len(SCHEME_COLUMNS))
        cols = ", ".join(SCHEME_COLUMNS)
        values = [data.get(col) for col in SCHEME_COLUMNS]
        cur.execute(f"INSERT INTO schemes ({cols}) VALUES ({placeholders})", values)
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()

def update_scheme(scheme_id: int, data: dict) -> None:
    conn = get_connection()
    try:
        cur = conn.cursor()
        set_clause = ", ".join([f"{col} = ?" for col in SCHEME_COLUMNS])
        values = [data.get(col) for col in SCHEME_COLUMNS] + [scheme_id]
        cur.execute(f"UPDATE schemes SET {set_clause} WHERE id = ?", values)
        conn.commit()
    finally:
        conn.close()

def delete_scheme(scheme_id: int) -> None:
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("DELETE FROM schemes WHERE id = ?", (scheme_id,))
        conn.commit()
    finally:
        conn.close()

def bulk_insert_schemes(df: pd.DataFrame) -> int:
    conn = get_connection()
    inserted = 0
    try:
        cur = conn.cursor()
        for _, row in df.iterrows():
            values = [row.get(col, "") for col in SCHEME_COLUMNS]
            cols = ", ".join(SCHEME_COLUMNS)
            placeholders = ", ".join(["?"] * len(SCHEME_COLUMNS))
            cur.execute(f"INSERT INTO schemes ({cols}) VALUES ({placeholders})", values)
            inserted += 1
        conn.commit()
        return inserted
    finally:
        conn.close()

def get_all_faq():
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("SELECT * FROM faq")
        return [dict(r) for r in cur.fetchall()]
    finally:
        conn.close()

def search_faq(user_question: str):
    faqs = get_all_faq()
    user_words = set(user_question.lower().split())
    best_match = None
    best_score = 0
    for faq in faqs:
        faq_words = set(faq["question"].lower().split())
        score = len(user_words & faq_words)
        if score > best_score:
            best_score = score
            best_match = faq
    if best_match and best_score >= 2:
        return best_match["answer"]
    return None

def add_faq(question: str, answer: str) -> None:
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute("INSERT INTO faq (question, answer) VALUES (?, ?)", (question, answer))
        conn.commit()
    finally:
        conn.close()

def add_application(scheme_id: int, applicant_name: str, age: int, gender: str,
                     occupation: str, income: int, community: str) -> None:
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(
            """INSERT INTO applications
               (scheme_id, applicant_name, age, gender, occupation, income, community, status)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (scheme_id, applicant_name, age, gender, occupation, income, community, "Submitted"),
        )
        conn.commit()
    finally:
        conn.close()

def get_stats() -> dict:
    df = get_all_schemes()
    if df.empty:
        return {"total": 0, "women": 0, "student": 0, "farmer": 0, "health": 0}
    return {
        "total": len(df),
        "women": int((df["category"] == "Women").sum()),
        "student": int((df["category"] == "Student").sum()),
        "farmer": int((df["category"] == "Farmer").sum()),
        "health": int((df["category"] == "Health").sum()),
    }
