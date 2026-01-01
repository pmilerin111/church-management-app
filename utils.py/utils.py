import sqlite3
from datetime import datetime

DB_NAME = "church.db"

# --- Database connection ---
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn

# --- Add member ---
def add_member(name, age, gender, contact):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO members (name, age, gender, contact) VALUES (?, ?, ?, ?)", (name, age, gender, contact))
    conn.commit()
    conn.close()

# --- Add donation ---
def add_donation(member_id, amount, date=None):
    if date is None:
        date = datetime.now().strftime("%Y-%m-%d")
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO donations (member_id, amount, date) VALUES (?, ?, ?)", (member_id, amount, date))
    conn.commit()
    conn.close()

# --- Add event ---
def add_event(title, date, description):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO events (title, date, description) VALUES (?, ?, ?)", (title, date, description))
    conn.commit()
    conn.close()

# --- Fetch all members ---
def fetch_members():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM members")
    rows = c.fetchall()
    conn.close()
    return rows

# --- Fetch all donations ---
def fetch_donations():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM donations")
    rows = c.fetchall()
    conn.close()
    return rows

# --- Fetch all events ---
def fetch_events():
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM events")
    rows = c.fetchall()
    conn.close()
    return rows
