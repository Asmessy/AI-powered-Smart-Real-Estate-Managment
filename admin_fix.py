import sqlite3
import os

db_path = os.path.join('instance', 'real_estate.db')
db = sqlite3.connect(db_path)
db.execute("UPDATE users SET role='admin' WHERE email='admin@gmail.com'")
db.commit()
print("Success! admin@gmail.com is now an admin.")
