import sqlite3
import os

db_path = r'e:\Real state managment\instance\real_estate.db'

if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM properties")
    rows = cursor.fetchall()
    
    print(f"Total properties: {len(rows)}")
    for row in rows:
        print(dict(row))
    
    conn.close()
else:
    print("Database not found")
