import sqlite3
import config
_EXPENSE_SELECT = """
    SELECT e.id, e.amount_cents, e.description, e.expense_date,
           e.category_id, c.name AS category, e.created_at
    FROM expenses e
    JOIN categories c ON c.id = e.category_id
"""


def add_category(conn,name):
    cur = conn.execute("INSERT INTO categories (name) VALUES(?)",(name,))
    conn.commit() 
    return cur.lastrowid

def get_category_by_name(conn,name):
    result = conn.execute("SELECT id,name FROM categories WHERE name = ?", (name,)).fetchone()
    return result


def get_or_create_category(conn,name):
    row = get_category_by_name(conn,name)
    if row is not None:
        return row["id"]
    return add_category(conn,name)


def list_categories(conn):
    result = conn.execute("SELECT id,name FROM categories ORDER BY name").fetchall()
    return result

def add_expense(conn, amount_cents, description, expense_date, category_id):
    cur = conn.execute(
        "INSERT INTO expenses (amount_cents, description, expense_date, category_id) VALUES (?, ?, ?, ?)",
        (amount_cents, description, expense_date, category_id),
    )
    conn.commit()
    return cur.lastrowid

