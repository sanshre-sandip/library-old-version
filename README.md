# Library Management (FastAPI + MySQL + React)

Quick guide to set up and run the project locally.

**Prerequisites**
- Python 3.10+ and pip
- MySQL server
- Node.js (for frontend)

**Environment files**
- Backend: create `backend/.env` (sample values are already present in repo). Example keys:

```
DATABASE_URL=mysql+pymysql://root:root@localhost:3306/library
MYSQL_USER=root
MYSQL_PASSWORD=root
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DB=library
SECRET_KEY=your_jwt_secret_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=360
```

- Frontend: create `frontend/.env` (or edit) with the backend URL:

```
REACT_APP_API_URL=http://localhost:8000
```

**Backend setup**

1. Install backend dependencies:

```bash
pip install -r backend/requirements.txt
```

2. Create the database and tables (script will create the DB if missing and run SQLAlchemy `create_all`):

```bash
python backend/create_db.py
```

3. Ensure one super-admin exists (script will add the `is_superadmin` column if missing and create a super-admin user):

```bash
python backend/ensure_superadmin.py
```

Default admin credentials (if not provided via env): `admin` / `admin`. Change these immediately in production.

4. Run the FastAPI server (from project root or `backend`):

```bash
uvicorn backend.main:app --reload
# or from inside backend/ folder:
# uvicorn main:app --reload
```

5. Quick check: list tables or verify server:

```bash
python backend/check_tables.py
curl http://127.0.0.1:8000
```

**Frontend setup**

1. Install deps and start dev server:

```bash
cd frontend
npm install
npm start
```

2. Open http://localhost:3000 in your browser (React dev server).

**Useful scripts**
- `backend/create_db.py`: creates the MySQL database if missing and runs `Base.metadata.create_all`.
- `backend/check_tables.py`: lists tables present in the configured database.
- `backend/ensure_superadmin.py`: ensures `librarians` table has `is_superadmin` column and creates a super-admin user if none exists.

**Notes & Security**
- The repository includes sample `.env` files—do not commit secrets.
- Using an empty or root MySQL password is insecure; prefer creating a dedicated DB user with a strong password and update `backend/.env`.
- Change default admin credentials immediately after first login.

If you want, I can:
- run the backend server for you now,
- update `backend/.env` to use a non-root app user, or
- add seed data SQL/INSERT scripts.
