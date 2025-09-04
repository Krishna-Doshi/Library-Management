# routes/borrow.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from ..models.borrowBook import Borrow
from ..models.user import User
from ..models.book import Books
from datetime import datetime

borrow_bp = Blueprint("borrow", __name__, url_prefix="/api/borrow")

@borrow_bp.post("/<int:book_id>")
@jwt_required()
def borrow_book(book_id):
    user_id = int(get_jwt_identity())
    
    # Check if user already has 3 active borrows
    active_borrows = Borrow.query.filter_by(user_id=user_id, returned_at=None).count()
    if active_borrows >= 3:
        return jsonify({"error": "You cannot borrow more than 3 books at a time"}), 400

    # Check if book exists
    book = Books.query.get(book_id)
    if not book:
        return jsonify({"error": "Book not found"}), 404

    # Check if already borrowed by this user
    existing = Borrow.query.filter_by(user_id=user_id, book_id=book_id, returned_at=None).first()
    if existing:
        return jsonify({"error": "You already borrowed this book"}), 400

    borrow = Borrow(user_id=user_id, book_id=book_id)
    db.session.add(borrow)
    db.session.commit()

    return jsonify(borrow.to_dict()), 201

@borrow_bp.get("/booksBorrowed")
@jwt_required()
def get_borrowed_books():
    user_id = int(get_jwt_identity())
    borrowed_books = (
        db.session.query(Borrow, Books)
        .join(Books, Borrow.book_id == Books.id)
        .filter(Borrow.user_id == user_id, Borrow.returned_at == None)
        .all()
    )
    result = []
    for borrow, book in borrowed_books:
        borrow_data = borrow.to_dict()
        borrow_data["title"] = book.title
        borrow_data["author"] = book.author
        result.append(borrow_data)
    return jsonify(result), 200

@borrow_bp.post("/return/<int:book_id>")
@jwt_required()
def return_book(book_id):
    user_id = int(get_jwt_identity())

    borrow = Borrow.query.filter_by(user_id=user_id, book_id=book_id, returned_at=None).first()
    if not borrow:
        return jsonify({"error": "No active borrow found for this book"}), 400

    borrow.returned_at = datetime.utcnow()
    db.session.commit()

    return jsonify({"message": "Book returned successfully", "borrow": borrow.to_dict()})
