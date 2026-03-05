"""Ensure a single super-admin exists.

This script will:
- add `is_superadmin` column to `librarians` table if it's missing
- create a super-admin user if none exists

Usage: python ensure_superadmin.py
"""
import os
from dotenv import load_dotenv
from sqlalchemy import text
from database import engine, SessionLocal
from passlib.context import CryptContext

load_dotenv()

ADMIN_USER = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASS = os.getenv("ADMIN_PASSWORD", "admin")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def ensure_column():
    with engine.connect() as conn:
        # Check if column exists
        res = conn.execute(text("SELECT COLUMN_NAME FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME='librarians' AND COLUMN_NAME='is_superadmin';"))
        exists = res.first()
        if not exists:
            print("Adding 'is_superadmin' column to 'librarians' table...")
            conn.execute(text("ALTER TABLE librarians ADD COLUMN is_superadmin BOOLEAN DEFAULT FALSE;"))
            conn.commit()
        else:
            print("'is_superadmin' column already present.")

def ensure_admin():
    db = SessionLocal()
    try:
        q = db.execute(text("SELECT librarian_id, librarian_name FROM librarians WHERE is_superadmin = TRUE LIMIT 1;"))
        row = q.first()
        if row:
            print(f"Super-admin already exists: {row[1]} (id={row[0]})")
            return

        # No superadmin found — create one
        hashed = pwd_context.hash(ADMIN_PASS)
        print(f"Creating super-admin user '{ADMIN_USER}' (default password may be '{ADMIN_PASS}')")
        db.execute(text("INSERT INTO librarians (librarian_name, password, active, is_superadmin) VALUES (:name, :pwd, TRUE, TRUE);"), {"name": ADMIN_USER, "pwd": hashed})
        db.commit()
        print("Super-admin created.")
    finally:
        db.close()

def main():
    ensure_column()
    ensure_admin()

if __name__ == '__main__':
    main()
