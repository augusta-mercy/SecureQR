import sqlite3


DATABASE = "secureqr.db"


# ==========================
# Create Database & Table
# ==========================

def create_database():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS history(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        message TEXT,

        encrypted TEXT,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )

    """)

    conn.commit()

    conn.close()


# ==========================
# Save History
# ==========================

def save_history(message, encrypted):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(

        "INSERT INTO history(message, encrypted) VALUES(?, ?)",

        (message, encrypted)

    )

    conn.commit()

    conn.close()


# ==========================
# Get History
# ==========================

def get_history():

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(

        "SELECT * FROM history ORDER BY id DESC"

    )

    data = cursor.fetchall()

    conn.close()

    return data


# ==========================
# Delete History
# ==========================

def delete_history(id):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(

        "DELETE FROM history WHERE id=?",

        (id,)

    )

    conn.commit()

    conn.close()