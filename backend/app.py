from dotenv import load_dotenv
load_dotenv()
from flask import Flask, jsonify, request
from flask_cors import CORS
from config import Config
from routes.auth import auth_bp
from routes.results import results_bp
from database import init_db, get_connection

app = Flask(__name__)
app.config.from_object(Config)
CORS(app, resources={r"/api/*": {"origins": app.config["FRONTEND_ORIGIN"]}})

_db_ready = False

# Vercel imports the app and never runs __main__, so create the tables on first use.
@app.before_request
def ensure_tables():
    global _db_ready
    if not _db_ready and request.path.startswith(("/api/auth", "/api/results")) and request.method != "OPTIONS":
        init_db()
        _db_ready = True

@app.get("/api/health")
def health():
    try:
        get_connection().close()
    except Exception:
        app.logger.exception("Database connection failed")
        return jsonify({"status": "error", "message": "API is running but the database is unreachable"}), 503
    return jsonify({"status": "ok", "message": "GradeFlow API and database are running"})

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(results_bp, url_prefix="/api/results")

@app.errorhandler(404)
def not_found(_):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def server_error(_):
    return jsonify({"error": "Server error. Check the database settings and the Vercel logs."}), 500

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
