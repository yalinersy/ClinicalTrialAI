import sqlite3

def init_db():
    conn = sqlite3.connect("clinical_trial.db")
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        adverse_event BOOLEAN
    )
    """)
    
    conn.commit()
    conn.close()

def add_patient(name, age, adverse_event=False):
    conn = sqlite3.connect("clinical_trial.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO patients (name, age, adverse_event) VALUES (?, ?, ?)",
                   (name, age, adverse_event))
    conn.commit()
    conn.close()

def get_patients():
    conn = sqlite3.connect("clinical_trial.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    rows = cursor.fetchall()
    conn.close()
    return rows
