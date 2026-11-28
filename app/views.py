from datetime import datetime, timezone

from flask import Flask, jsonify, request

from app.storage import categories, users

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

@app.route("/user", methods=["POST"])
def create_user():
    """Створює нового користувача з тіла запиту."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error_response(
            "invalid_request", "Request body must be a JSON object", 400
        )

    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return error_response(
            "invalid_request",
            "Field 'name' is required and must be a non-empty string",
            400,
        )

    user = users.create({"name": name.strip()})
    return jsonify(user), 201

@app.route("/user/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    """Видаляє користувача за id."""
    if not users.delete(user_id):
        return error_response("not_found", f"User {user_id} not found", 404)
    return "", 204

@app.route("/category", methods=["GET"])
def get_categories():
    """Повертає список усіх категорій."""
    return jsonify(categories.all()), 200


@app.route("/category", methods=["POST"])
def create_category():
    """Створює нову категорію з тіла запиту."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error_response(
            "invalid_request", "Request body must be a JSON object", 400
        )

    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return error_response(
            "invalid_request",
            "Field 'name' is required and must be a non-empty string",
            400,
        )

    category = categories.create({"name": name.strip()})
    return jsonify(category), 201


@app.route("/category/<int:category_id>", methods=["DELETE"])
def delete_category(category_id):
    """Видаляє категорію за id."""
    if not categories.delete(category_id):
        return error_response(
            "not_found", f"Category {category_id} not found", 404
        )
    return "", 204

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
