# A Plus Backend (FastAPI + MySQL 8)

## 1. Prerequisites

1. **Python 3.11+** (tested on Python 3.14.3 on Apple Silicon).
2. **MySQL 8.0+** (Community Server) and **MySQL Workbench** (optional GUI):
   - macOS (Homebrew): `brew install mysql && brew services start mysql`
   - Or download MySQL 8 Community Server and MySQL Workbench from [dev.mysql.com](https://dev.mysql.com/downloads/).

## 2. Create Databases & User

Connect to MySQL as `root` (via `mysql -u root -p` or MySQL Workbench) and run:

```sql
CREATE DATABASE IF NOT EXISTS aplus
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE DATABASE IF NOT EXISTS aplus_test
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'aplus'@'localhost' IDENTIFIED BY 'CHANGE_ME';
CREATE USER IF NOT EXISTS 'aplus'@'127.0.0.1' IDENTIFIED BY 'CHANGE_ME';

GRANT ALL PRIVILEGES ON aplus.* TO 'aplus'@'localhost';
GRANT ALL PRIVILEGES ON aplus.* TO 'aplus'@'127.0.0.1';
GRANT ALL PRIVILEGES ON aplus_test.* TO 'aplus'@'localhost';
GRANT ALL PRIVILEGES ON aplus_test.* TO 'aplus'@'127.0.0.1';

FLUSH PRIVILEGES;
```

## 3. Environment Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `backend/.env` with your real values:

- `DATABASE_URL=mysql+pymysql://aplus:CHANGE_ME@127.0.0.1:3306/aplus?charset=utf8mb4`
- `TEST_DATABASE_URL=mysql+pymysql://aplus:CHANGE_ME@127.0.0.1:3306/aplus_test?charset=utf8mb4`
- `JWT_SECRET=<at-least-32-bytes-secret>` (generate with `python -c "import secrets; print(secrets.token_urlsafe(48))"`)
- `JWT_EXPIRE_MINUTES=60`
- `APP_ENV=dev`
- `CORS_ORIGINS=http://127.0.0.1:5500,http://localhost:5500`

## 4. Migrations, Seed & Run

```bash
alembic upgrade head
python scripts/seed.py
uvicorn app.main:app --reload --port 8000
```

## 5. Run Tests (against `TEST_DATABASE_URL`)

```bash
python -m pytest
```

## 6. Seeded Demo Accounts

| Account | Password | Role |
|---|---|---|
| `student@aplus.edu` | `Student123` | `student` |
| `doctor@aplus.edu` | `Doctor123` | `doctor` |
| `dept@aplus.edu` | `Dept123` | `department_admin` |
| `dean@aplus.edu` | `Dean123` | `super_admin` |
