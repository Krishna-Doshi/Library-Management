from flask import Blueprint, jsonify, request
from .. import db
from ..models.user import User
from flask_jwt_extended import create_access_token

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

#Register User
@auth_bp.post("/register")
def register_user():
    data = request.json
    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"error": "Username already exists"}), 400

    new_user = User(
        username=data["username"],
        email=data["email"],
        role=data.get("role", "user")
    )
    new_user.set_password(data["password"])
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "User registered successfully"}), 201

@auth_bp.post("/login")
def login_user():
    data = request.json
    user = User.query.filter_by(username=data["username"]).first()

    if not user or not user.check_password(data["password"]):
        return jsonify({"error": "Invalid credentials"}), 401

    access_token = create_access_token(
    identity=str(user.id),   # subject must be string
    additional_claims={"role": user.role}
    )
    return jsonify({"access_token": access_token, "role": user.role}), 200