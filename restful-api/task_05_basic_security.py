import os
import secrets

from flask import Flask, jsonify
from flask import request

from flask_httpauth import HTTPBasicAuth
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    get_jwt_identity,
    get_jwt,
    jwt_required
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)


app = Flask(__name__)

# Configure JWT security
app.config["JWT_SECRET_KEY"] = os.environ.get(
    "JWT_SECRET_KEY",
    secrets.token_hex(32)
)

jwt = JWTManager(app)

# Set up Basic Authentication
auth = HTTPBasicAuth()

# Store users in memory with hashed passwords
users = {
    "user1": {
        "username": "user1",
        "password": generate_password_hash("password"),
        "role": "user"
    },
    "admin1": {
        "username": "admin1",
        "password": generate_password_hash("password"),
        "role": "admin"
    }
}


# Verify Basic Authentication credentials
@auth.verify_password
def verify_password(username, password):
    if username in users:
        return check_password_hash(
            users[username]["password"],
            password
        )

    return False


# Basic Authentication protected route
@app.route("/basic-protected")
@auth.login_required
def basic_protected():
    return "Basic Auth: Access Granted"


# Login route to generate JWT tokens
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid credentials"}), 401

    username = data.get("username")
    password = data.get("password")

    if username not in users:
        return jsonify({"error": "Invalid credentials"}), 401

    if not check_password_hash(users[username]["password"], password or ""):
        return jsonify({"error": "Invalid credentials"}), 401

    access_token = create_access_token(
        identity=username,
        additional_claims={"role": users[username]["role"]}
    )

    return jsonify({"access_token": access_token}), 200


# JWT authentication protected route
@app.route("/jwt-protected")
@jwt_required()
def jwt_protected():
    return "JWT Auth: Access Granted"


# Admin-only protected route
@app.route("/admin-only")
@jwt_required()
def admin_only():
    claims = get_jwt()

    if claims.get("role") != "admin":
        return jsonify({"error": "Admin access required"}), 403

    return "Admin Access: Granted"


# Handle missing JWT tokens
@jwt.unauthorized_loader
def handle_unauthorized_error(error):
    return jsonify({"error": "Missing or invalid token"}), 401


# Handle invalid JWT tokens
@jwt.invalid_token_loader
def handle_invalid_token_error(error):
    return jsonify({"error": "Invalid token"}), 401


# Handle expired JWT tokens
@jwt.expired_token_loader
def handle_expired_token_error(jwt_header, jwt_payload):
    return jsonify({"error": "Token has expired"}), 401


# Handle revoked JWT tokens
@jwt.revoked_token_loader
def handle_revoked_token_error(jwt_header, jwt_payload):
    return jsonify({"error": "Token has been revoked"}), 401


# Handle fresh token errors
@jwt.needs_fresh_token_loader
def handle_needs_fresh_token_error(jwt_header, jwt_payload):
    return jsonify({"error": "Fresh token required"}), 401


if __name__ == "__main__":
    app.run()
