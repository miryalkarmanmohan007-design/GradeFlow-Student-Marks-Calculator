# GradeFlow — Full-stack Student Marks Calculator

Frontend: React 19 + Vite 6. Backend: Flask REST API. Database: MySQL 8.

## Run backend
1. Make sure MySQL Server is running.
2. Create the database in MySQL:
   `CREATE DATABASE IF NOT EXISTS gradeflow_db;`
3. Open a terminal in `backend`.
4. Create and activate a virtual environment:
   `python -m venv venv`
   Windows: `venv\Scripts\activate`
5. Install dependencies: `pip install -r requirements.txt`
6. Set your MySQL password in `backend/config.py` (DB_PASSWORD), or set environment variables.
7. Run: `python app.py`
8. Check `http://127.0.0.1:5000/api/health`.

## Run frontend
Open a second terminal in the project root:
1. `npm install`
2. `npm run dev`
3. Open the Vite URL, normally `http://localhost:5173`.

## Features
- Server-backed signup/login with hashed passwords.
- Time-limited signed authentication tokens.
- Per-user student results.
- Add, view, edit and delete marks.
- Server-side total, percentage and grade calculation.
- MySQL persistence.

Existing demo accounts and results stored in browser localStorage are not automatically migrated. Create a new account through the updated signup page.
