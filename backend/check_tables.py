"""Check and list tables in the configured MySQL database using SQLAlchemy engine."""
from database import engine
from sqlalchemy import inspect

def main():
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    if not tables:
        print("No tables found in the database.")
    else:
        print("Tables found:")
        for t in tables:
            print(" -", t)

if __name__ == "__main__":
    main()
