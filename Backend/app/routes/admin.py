from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models.user import User
from ..models.borrowBook import Borrow
from ..models.book import Books as Book
from ..utils.decorators import admin_required
from app import db

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")

@admin_bp.get("/users")
@jwt_required()
@admin_required
def get_users():
    # Query users with role 'user'
    users = User.query.filter_by(role="user").all()
    user_list = []
    for u in users:
        # Count borrowed books where returned_at is null for each user
        borrowed_count = Borrow.query.filter_by(user_id=u.id, returned_at=None).count()
        user_list.append({
            "id": u.id,
            "username": u.username,
            "email": u.email,
            "role": u.role,
            "borrowed_books_count": borrowed_count
        })
    return jsonify(user_list), 200

@admin_bp.get("/borrowed")
@jwt_required()
@admin_required
def get_borrowed_books():
    borrowed = (
        db.session.query(
            Borrow.id.label("borrow_id"),
            User.username.label("borrowed_by"),
            Book.title.label("book_title"),
            Book.author.label("book_author"),
            Borrow.borrowed_at,
            Borrow.returned_at
        )
        .join(User, Borrow.user_id == User.id)
        .join(Book, Borrow.book_id == Book.id)
        .filter(Borrow.returned_at.is_(None))
        .order_by(Borrow.borrowed_at.desc())
        .all()
    )

    return jsonify([dict(b._mapping) for b in borrowed]), 200
