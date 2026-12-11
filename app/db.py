import sqlite3
import mysql.connector
import os
from flask import current_app, g
from werkzeug.security import generate_password_hash

# ── Fixed admin credentials ──────────────────────────────────────────────────
ADMIN_EMAIL    = 'admin@gmail.com'
ADMIN_PASSWORD = 'Admin@123'
ADMIN_NAME     = 'Admin'

class DBWrapper:
    """A wrapper to provide a consistent interface for both SQLite and MySQL."""
    def __init__(self, connection, db_type):
        self.connection = connection
        self.db_type = db_type

    def execute(self, query, params=None):
        # Convert placeholders if needed (Assuming we write in SQLite style '?' and convert to '%s' for MySQL)
        if self.db_type == 'mysql':
            query = query.replace('?', '%s')
            cursor = self.connection.cursor(dictionary=True)
        else:
            cursor = self.connection.cursor()
            
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor

    def commit(self):
        self.connection.commit()

    def close(self):
        self.connection.close()

def get_db():
    if 'db' not in g:
        db_type = current_app.config.get('DB_TYPE', 'sqlite')
        if db_type == 'mysql':
            # Connect to MySQL first without a database to ensure it exists
            temp_conn = mysql.connector.connect(
                host=current_app.config['MYSQL_HOST'],
                user=current_app.config['MYSQL_USER'],
                password=current_app.config['MYSQL_PASSWORD'],
                port=current_app.config.get('MYSQL_PORT', 3306)
            )
            cursor = temp_conn.cursor()
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {current_app.config['MYSQL_DB']}")
            temp_conn.close()

            # Now connect to the actual database
            g.db_conn = mysql.connector.connect(
                host=current_app.config['MYSQL_HOST'],
                user=current_app.config['MYSQL_USER'],
                password=current_app.config['MYSQL_PASSWORD'],
                database=current_app.config['MYSQL_DB'],
                port=current_app.config.get('MYSQL_PORT', 3306)
            )
            g.db = DBWrapper(g.db_conn, 'mysql')
        else:
            g.db_conn = sqlite3.connect(
                current_app.config['DATABASE'],
                detect_types=sqlite3.PARSE_DECLTYPES
            )
            g.db_conn.row_factory = sqlite3.Row
            g.db = DBWrapper(g.db_conn, 'sqlite')
            g.db_conn.execute("PRAGMA journal_mode=WAL")
    return g.db

def close_db(e=None):
    db_conn = g.pop('db_conn', None)
    if db_conn is not None:
        db_conn.close()

def init_db(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        db = get_db()
        db_type = app.config.get('DB_TYPE', 'sqlite')
        
        # SQL Syntax differences
        auto_inc = "AUTO_INCREMENT" if db_type == 'mysql' else "AUTOINCREMENT"
        curr_time = "CURRENT_TIMESTAMP" if db_type == 'mysql' else "(datetime('now','localtime'))"
        
        # ── Users table ──────────────────────────────────────────────────────
        db.execute(f"""
            CREATE TABLE IF NOT EXISTS users (
                id         INTEGER PRIMARY KEY {auto_inc},
                name       VARCHAR(255) NOT NULL,
                email      VARCHAR(255) NOT NULL UNIQUE,
                password   VARCHAR(255) NOT NULL,
                role       VARCHAR(50)  NOT NULL DEFAULT 'customer',
                created_at TIMESTAMP DEFAULT {curr_time}
            )
        """)

        # ── Properties table ─────────────────────────────────────────────────
        db.execute(f"""
            CREATE TABLE IF NOT EXISTS properties (
                id             INTEGER PRIMARY KEY {auto_inc},
                title          VARCHAR(255) NOT NULL,
                location       VARCHAR(255) NOT NULL,
                price          VARCHAR(100) NOT NULL,
                land_size      VARCHAR(100) NOT NULL,
                bedrooms       INTEGER NOT NULL DEFAULT 1,
                feature        VARCHAR(255) NOT NULL DEFAULT 'Garden',
                image_url      VARCHAR(255) NOT NULL DEFAULT 'images/villa1.jpg',
                status         VARCHAR(50)  NOT NULL DEFAULT 'active',
                created_at     TIMESTAMP DEFAULT {curr_time}
            )
        """)

        # ── Wishlist table ───────────────────────────────────────────────────
        db.execute(f"""
            CREATE TABLE IF NOT EXISTS wishlist (
                id          INTEGER PRIMARY KEY {auto_inc},
                user_id     INTEGER NOT NULL,
                property_id INTEGER NOT NULL,
                created_at  TIMESTAMP DEFAULT {curr_time},
                UNIQUE(user_id, property_id)
            )
        """)

        # ── Bookings table ───────────────────────────────────────────────────
        db.execute(f"""
            CREATE TABLE IF NOT EXISTS bookings (
                id          INTEGER PRIMARY KEY {auto_inc},
                user_id     INTEGER NOT NULL,
                property_id INTEGER NOT NULL,
                status      VARCHAR(50) DEFAULT 'pending',
                created_at  TIMESTAMP DEFAULT {curr_time}
            )
        """)

        # ── Activity log table ───────────────────────────────────────────────
        db.execute(f"""
            CREATE TABLE IF NOT EXISTS activity_log (
                id         INTEGER PRIMARY KEY {auto_inc},
                user_name  VARCHAR(255) NOT NULL,
                user_email VARCHAR(255) NOT NULL,
                action     VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT {curr_time}
            )
        """)

        # ── Enquiries table ──────────────────────────────────────────────────
        db.execute(f"""
            CREATE TABLE IF NOT EXISTS enquiries (
                id         INTEGER PRIMARY KEY {auto_inc},
                name       VARCHAR(255) NOT NULL,
                email      VARCHAR(255) NOT NULL,
                subject    VARCHAR(255),
                message    TEXT NOT NULL,
                status     VARCHAR(50) DEFAULT 'new',
                created_at TIMESTAMP DEFAULT {curr_time}
            )
        """)

        # ── User Listings table (user-submitted properties for admin review) ──
        db.execute(f"""
            CREATE TABLE IF NOT EXISTS user_listings (
                id            INTEGER PRIMARY KEY {auto_inc},
                user_id       INTEGER NOT NULL,
                user_name     VARCHAR(255) NOT NULL,
                user_email    VARCHAR(255) NOT NULL,
                title         VARCHAR(255) NOT NULL,
                location      VARCHAR(255) NOT NULL,
                price         VARCHAR(100) NOT NULL,
                land_size     VARCHAR(100) NOT NULL,
                bedrooms      INTEGER NOT NULL DEFAULT 1,
                has_pool      TINYINT(1) NOT NULL DEFAULT 0,
                has_garden    TINYINT(1) NOT NULL DEFAULT 0,
                has_balcony   TINYINT(1) NOT NULL DEFAULT 0,
                image_url     VARCHAR(255) NOT NULL DEFAULT 'images/villa1.jpg',
                status        VARCHAR(50)  NOT NULL DEFAULT 'pending',
                admin_note    TEXT,
                property_id   INTEGER,
                created_at    TIMESTAMP DEFAULT {curr_time},
                updated_at    TIMESTAMP DEFAULT {curr_time}
            )
        """)

        db.commit()

        # Seed admin
        existing = db.execute("SELECT id FROM users WHERE email = ?", (ADMIN_EMAIL,)).fetchone()
        if not existing:
            db.execute(
                "INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)",
                (ADMIN_NAME, ADMIN_EMAIL, generate_password_hash(ADMIN_PASSWORD), 'admin')
            )
            db.commit()
            print(f"[DB] Admin seeded: {ADMIN_EMAIL}")

        print(f"[DB] {db_type.upper()} Ready.")

def log_activity(db, user_name, user_email, action):
    db.execute(
        "INSERT INTO activity_log (user_name, user_email, action) VALUES (?, ?, ?)",
        (user_name, user_email, action)
    )
    db.commit()
