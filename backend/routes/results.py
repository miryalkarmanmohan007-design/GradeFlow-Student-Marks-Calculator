import uuid
from decimal import Decimal, InvalidOperation
from flask import Blueprint, request, jsonify
from database import get_connection
from auth_utils import token_required

results_bp = Blueprint("results", __name__)
SUBJECTS = ["Mathematics", "Science", "English", "Social Studies", "Computer Science"]
DB_COLUMNS = ["mathematics", "science", "english", "social_studies", "computer_science"]

def calculate(marks):
    total = sum(marks)
    percentage = round(total / 5, 2)
    passed = all(mark >= 35 for mark in marks)
    if not passed: grade = "F"
    elif percentage >= 90: grade = "A+"
    elif percentage >= 80: grade = "A"
    elif percentage >= 70: grade = "B"
    elif percentage >= 60: grade = "C"
    elif percentage >= 50: grade = "D"
    else: grade = "E"
    return total, percentage, grade, passed

def serialize(row):
    marks = {subject: float(row[col]) for subject, col in zip(SUBJECTS, DB_COLUMNS)}
    return {
        "id": row["id"], "name": row["student_name"], "roll": row["roll_number"],
        "marks": marks, "total": float(row["total"]), "percentage": float(row["percentage"]),
        "grade": row["grade"], "passed": bool(row["passed"]),
        "date": row["created_at"].strftime("%Y-%m-%d")
    }

def validate_payload(data):
    name = str(data.get("name", "")).strip()
    roll = str(data.get("roll", "")).strip()
    incoming = data.get("marks")
    if not name or not roll or not isinstance(incoming, dict):
        return None, "Student name, roll number and marks are required."
    try:
        marks = [Decimal(str(incoming.get(s, ""))) for s in SUBJECTS]
    except (InvalidOperation, ValueError):
        return None, "Enter a valid number for every subject."
    if any(not m.is_finite() or m < 0 or m > 100 for m in marks):
        return None, "Marks must be between 0 and 100 for every subject."
    return (name, roll, marks), None

@results_bp.get("")
@token_required
def list_results(user):
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM results WHERE user_id=%s ORDER BY created_at DESC", (user["id"],))
    rows = cur.fetchall()
    cur.close(); conn.close()
    return jsonify([serialize(row) for row in rows])

@results_bp.post("")
@token_required
def create_result(user):
    data = request.get_json(silent=True) or {}
    parsed, error = validate_payload(data)
    if error:
        return jsonify({"error": error}), 400

    name, roll, marks = parsed
    total, pct, grade, passed = calculate(marks)
    result_id = str(uuid.uuid4())

    conn = get_connection()
    cur = conn.cursor()
    values = (result_id, user["id"], name, roll, *marks, total, pct, grade, passed)
    placeholders = ",".join(["%s"] * len(values))
    sql = f"""INSERT INTO results
        (id,user_id,student_name,roll_number,{",".join(DB_COLUMNS)},total,percentage,grade,passed)
        VALUES ({placeholders})"""
    cur.execute(sql, values)
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"message": "Result saved.", "id": result_id}), 201

@results_bp.put("/<result_id>")
@token_required
def update_result(user, result_id):
    data = request.get_json(silent=True) or {}
    parsed, error = validate_payload(data)
    if error: return jsonify({"error": error}), 400
    name, roll, marks = parsed
    total, pct, grade, passed = calculate(marks)
    conn = get_connection(); cur = conn.cursor()
    # MySQL reports 0 changed rows when nothing differs, so check existence separately.
    cur.execute("SELECT id FROM results WHERE id=%s AND user_id=%s", (result_id, user["id"]))
    if not cur.fetchone():
        cur.close(); conn.close()
        return jsonify({"error": "Result not found."}), 404
    assignments = ",".join([f"{col}=%s" for col in DB_COLUMNS])
    cur.execute(
        f"""UPDATE results SET student_name=%s, roll_number=%s, {assignments},
        total=%s, percentage=%s, grade=%s, passed=%s
        WHERE id=%s AND user_id=%s""",
        (name, roll, *marks, total, pct, grade, passed, result_id, user["id"])
    )
    conn.commit()
    cur.close(); conn.close()
    return jsonify({"message": "Result updated."})

@results_bp.delete("/<result_id>")
@token_required
def delete_result(user, result_id):
    conn = get_connection(); cur = conn.cursor()
    cur.execute("DELETE FROM results WHERE id=%s AND user_id=%s", (result_id, user["id"]))
    conn.commit()
    changed = cur.rowcount
    cur.close(); conn.close()
    if not changed: return jsonify({"error": "Result not found."}), 404
    return jsonify({"message": "Result deleted."})
