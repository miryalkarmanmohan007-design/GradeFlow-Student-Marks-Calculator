from functools import wraps
from flask import request, jsonify, current_app
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from database import get_connection

def make_token(user_id):
    serializer = URLSafeTimedSerializer(current_app.config["JWT_SECRET"])
    return serializer.dumps({"user_id": user_id})

def token_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer "):
            return jsonify({"error": "Authentication token is required."}), 401
        token = header.split(" ", 1)[1]
        serializer = URLSafeTimedSerializer(current_app.config["JWT_SECRET"])
        try:
            payload = serializer.loads(token, max_age=60 * 60 * 24)
            user_id = int(payload["user_id"])
        except (BadSignature, SignatureExpired, KeyError, ValueError, TypeError):
            return jsonify({"error": "Your session is invalid or expired. Please log in again."}), 401
        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT id, name, email FROM users WHERE id=%s", (user_id,))
        user = cur.fetchone()
        cur.close()
        conn.close()
        if not user:
            return jsonify({"error": "User account was not found."}), 401
        return fn(user, *args, **kwargs)
    return wrapper
