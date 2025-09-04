from .books import books_bp
from .auth import auth_bp
from .borrow import borrow_bp
from .admin import admin_bp

def register_routes(app):
    app.register_blueprint(books_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(borrow_bp)
    app.register_blueprint(admin_bp)