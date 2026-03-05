"""Create MySQL database (if missing) and create tables defined in modelTables.

Usage: python create_db.py
"""
import os
from dotenv import load_dotenv
from urllib.parse import urlparse
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL:
    parsed = urlparse(DATABASE_URL)
    DB_NAME = parsed.path.lstrip("/")
    SERVER_URL = f"{parsed.scheme}://{parsed.netloc}"
else:
    user = os.getenv("MYSQL_USER", "root")
    password = os.getenv("MYSQL_PASSWORD", "")
    host = os.getenv("MYSQL_HOST", "localhost")
    port = os.getenv("MYSQL_PORT", "3306")
    DB_NAME = os.getenv("MYSQL_DB", "library")
    SERVER_URL = f"mysql+pymysql://{user}:{password}@{host}:{port}"

print(f"Ensuring database '{DB_NAME}' exists on server {SERVER_URL}")

# Connect to server (no database) and create database if not exists
engine_server = create_engine(SERVER_URL)
with engine_server.connect() as conn:
    conn.execute(text(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"))
    conn.execute(text(f"USE `{DB_NAME}`;"))
    conn.commit()

# Now create tables using SQLAlchemy models
engine_db = create_engine(f"{SERVER_URL}/{DB_NAME}")

from modelTables import Base  # import models' Base

print("Creating tables...")
Base.metadata.create_all(bind=engine_db)
print("Done.")
