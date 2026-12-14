# GradeFlow Flask backend

## 1. Requirements
- Python 3.10+
- MySQL Server 8.0 running
- Node.js 20.19+ or 22.12+

## 2. Create database
Open MySQL Workbench or MySQL command line and run:
```sql
CREATE DATABASE IF NOT EXISTS gradeflow_db;
```

## 3. Configure backend
Open a terminal inside `backend`:
```bash
python -m venv venv
```
Windows:
```bash
venv\\Scripts\\activate
```
macOS/Linux:
```bash
source venv/bin/activate
```
Install packages:
```bash
pip install -r requirements.txt
```
Edit `config.py` and set `DB_USER` and `DB_PASSWORD` to your MySQL credentials. The default MySQL user is `root` and the default password is blank. For a different setup, set environment variables instead.

Start Flask:
```bash
python app.py
```
On first start, Flask creates the `users` and `results` tables automatically.
Health check: http://127.0.0.1:5000/api/health

## 4. Start React
Open a second terminal in the project root (`gradeflow-marks-editor`):
```bash
npm install
npm run dev
```
Open the Vite URL, usually http://localhost:5173.

## 5. Test
1. Sign up with a new email and password (minimum 6 characters).
2. Log in using that account.
3. Add a student's name, roll number and five subject marks.
4. Refresh the page. The result should still appear.
5. Edit and delete a result.
6. Sign up with another account and confirm the first account's results are not visible.

## Notes
- Passwords are hashed on the server using Werkzeug.
- API routes require a signed, time-limited bearer token.
- SQL queries use parameters.
- Keep secret keys private and replace the development defaults before deployment.
- Existing browser-only demo accounts/results are not migrated automatically. Create accounts again using the Flask-backed signup page.
