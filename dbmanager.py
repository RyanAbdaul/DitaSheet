import sqlite3
from Binary_Search_Trees import BST as bst

DB_FILE = 'database.db'

def query_db(query, args=(), one=False):
    """A helper to handle connections and fetching."""
    # Using a context manager ensures the connection closes properly even if errors happen
    with sqlite3.connect(DB_FILE) as conn:
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()    
        cur.execute(query, args)
        rv = cur.fetchall()
        conn.commit()
    
    # Converting rows to true dictionaries for easier manipulation later
    results = [dict(row) for row in rv] if rv else []
    return (results[0] if results else None) if one else results

def create_user(email, password):
    query_db("INSERT INTO users (email, password) VALUES (?, ?)", (email, password))

def get_user_by_email(email):
    return query_db("SELECT * FROM users WHERE email = ?", (email,), one=True)

def update_cell(cell_id, value, email):
    # 'INSERT OR REPLACE' handles both creating a new cell and updating an existing one
    return query_db("INSERT OR REPLACE INTO cells (cell_id, value, user_email) VALUES (?, ?, ?)", (cell_id, value, email))

def get_all_cells(email):
    # Fetches all rows from the cells table
    return query_db("SELECT * FROM cells WHERE user_email = ?", (email,))

def get_all_emails():
    return query_db("SELECT email from users WHERE email != ''")

emails = get_all_emails()
root = bst.CreateBST()

for row in emails:
    bst.Insert(root, row['email'])




