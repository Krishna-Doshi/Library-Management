from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from .config import DevConfig
from flask_jwt_extended import JWTManager

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(DevConfig)

    # Enable JWT
    app.config["JWT_SECRET_KEY"] = "super-secret-key"  # change in production
    jwt = JWTManager(app)

    
     # Enable global CORS for /api/*
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    db.init_app(app)

    # Import models and create tables
    with app.app_context():
        from .models.book import Books
        from .models.user import User
        from .models.borrowBook import Borrow
        db.create_all()

    # Register routes
    from .routes import register_routes
    register_routes(app)

    

    @app.get("/api/health")
    def health():
        return jsonify(status="ok", service="library-backend"), 200

    return app
