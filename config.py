import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = 'property-hub-super-secret-2024'   # Change in production!

    # ── Database Toggle (mysql or sqlite) ────────────────────────────────────
    DB_TYPE = 'mysql' 

    # ── SQLite Config ────────────────────────────────────────────────────────
    DATABASE = os.path.join(BASE_DIR, 'instance', 'real_estate.db')

    # ── MySQL Config (XAMPP Default) ─────────────────────────────────────────
    MYSQL_HOST     = '127.0.0.1'
    MYSQL_USER     = 'root'
    MYSQL_PASSWORD = ''
    MYSQL_DB       = 'real_estate_db'
    MYSQL_PORT     = 3307
