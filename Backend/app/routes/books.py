from ..models.book import Books
from .. import db
from flask import Blueprint, jsonify, request
from flask_cors import cross_origin
from flask_jwt_extended import jwt_required, get_jwt_identity,get_jwt


books_bp = Blueprint("books", __name__,  url_prefix="/api/books", )


@books_bp.route("/", methods=["GET", "OPTIONS"], strict_slashes=False)
@cross_origin()
@jwt_required()
def get_books():
    query = Books.query

    # Collect query parameters
    title = request.args.get("title")
    author = request.args.get("author")

    # Apply filters if present
    if title:
        query = query.filter(Books.title.ilike(f"%{title}%"))
    if author:
        query = query.filter(Books.author.ilike(f"%{author}%"))

    books = query.all()
    return jsonify([b.to_dict() for b in books]), 200


@books_bp.route("/<int:book_id>", methods=["GET"])
@cross_origin()
@jwt_required()
def get_book(book_id):
    book = Books.query.get(book_id)
    if not book:
        return jsonify({"error": "No book found for given id"}), 404
    return jsonify(book.to_dict()), 200

@books_bp.route("/", methods=["POST", "OPTIONS"], strict_slashes=False)
@cross_origin()
@jwt_required()
def create_book():
    claims = get_jwt()
    user_id = get_jwt_identity()

    if claims["role"] != "admin":
        return jsonify({"error": "Admins only!"}), 403
    data = request.json
    new_book = Books(title=data["title"], author=data["author"])
    db.session.add(new_book)
    db.session.commit()
    return jsonify(new_book.to_dict()), 201

@books_bp.route("/<int:book_id>", methods=["PUT"])
@cross_origin()
@jwt_required()
def update_book(book_id):
    book = Books.query.get(book_id)
    if not book:
        return jsonify({"error": "Book not found"}), 404
    
    data = request.json
    book.title = data.get("title", book.title)
    book.author = data.get("author", book.author)
    db.session.commit()
    return jsonify(book.to_dict()), 200

@books_bp.route("/<int:book_id>", methods=["DELETE"])
@cross_origin()
@jwt_required()
def delete_book(book_id):
    book = Books.query.get(book_id)
    if not book:
        return jsonify({"error": "Book not found"}), 404
    db.session.delete(book)
    db.session.commit()
    return jsonify({"message": "Book deleted"}), 200
BOOK_NOT_FOUND_MSG = "Book not found"


