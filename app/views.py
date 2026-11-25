from datetime import datetime, timezone

from flask import Flask, jsonify, request

from app.storage import users

app = Flask(__name__)


def utc_now_iso() -> str:
    """Поточний час UTC у форматі ISO 8601."""
    return datetime.now(timezone.utc).isoformat()

def error_response(error, message, status):
    """Єдиний формат JSON-помилки для всього API."""
    return jsonify({"error": error, "message": message}), status

@app.route("/healthz/live", methods=["GET"])
def liveness_check():
    """Liveness: процес застосунку працює."""
    return jsonify({
        "status": "alive",
        "timestamp": utc_now_iso(),
    }), 200


@app.route("/healthz/ready", methods=["GET"])
def readiness_check():
    """Readiness: застосунок готовий приймати трафік."""
    # На етапі Лабораторної №1 підключення до БД відсутнє
    return jsonify({
        "status": "ready",
        "database": "not_connected_yet",
        "timestamp": utc_now_iso(),
    }), 200

@app.route("/users", methods=["GET"])
def get_users():
    """Повертає список усіх користувачів."""
    return jsonify(users.all()), 200


@app.route("/user/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """Повертає одного користувача за id."""
    user = users.get(user_id)
    if user is None:
        return error_response("not_found", f"User {user_id} not found", 404)
    return jsonify(user), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
