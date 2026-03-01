from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    CORS(app)
    from app.config.settings import config
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///sentiment.db')
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
    db.init_app(app)
    with app.app_context():
        from app.config.settings import Base, init_db
        init_db(app.config['SQLALCHEMY_DATABASE_URI'])
    from app.routes.api import api_bp
    from app.routes.ui import ui_bp
    app.register_blueprint(api_bp)
    app.register_blueprint(ui_bp)
    @app.errorhandler(404)
    def not_found(e): return {'error': 'Not found'}, 404
    @app.errorhandler(500)
    def server_error(e): return {'error': 'Server error'}, 500
    return app
