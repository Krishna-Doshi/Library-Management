from flask_jwt_extended import get_jwt_identity
from functools import wraps
from flask import jsonify
from ..models.user import User   # relative import, adjust if needed

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user_id = int(get_jwt_identity())
        user = User.query.get(user_id)
        if not user or user.role != "admin":
            return jsonify({"error": "Admin access required"}), 403
        return fn(*args, **kwargs)
    return wrapper
