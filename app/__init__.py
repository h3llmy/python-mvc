from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize DB
    db.init_app(app)
    
    # Register blueprints (Controllers)
    from .controllers.product_controller import product_bp
    from .controllers.main_controller import main_bp
    
    app.register_blueprint(product_bp)
    app.register_blueprint(main_bp)
    
    with app.app_context():
        from . import models  # Import models to ensure they are registered
        db.create_all()  # Create tables on startup for simplicity
    
    return app
