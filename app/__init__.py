from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///crime_analytics.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    from app.routes.auth import auth
    from app.routes.complaints import complaints
    from app.routes.analytics import analytics
    from app.routes.reports import reports
    from app.routes.main import main

    app.register_blueprint(auth, url_prefix='/auth')
    app.register_blueprint(complaints, url_prefix='/complaints')
    app.register_blueprint(analytics, url_prefix='/analytics')
    app.register_blueprint(reports, url_prefix='/reports')
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()
        from app.models.user import User
        from app.utils.seed import seed_data
        seed_data()

    return app
