from flask import Flask
from dotenv import load_dotenv
import os

from app.extensions import db, migrate, login_manager
from app.configs import DevConf, ProdConf
from app.routes.main_bp import main_bp
from app.routes.auth_bp import auth_bp

load_dotenv()

isDev = os.getenv("FLASK_DEBUG", "True")


def create_app():
    # APP FACTORY
    app = Flask(__name__)
    if isDev == "True":
        app.config.from_object(DevConf)
    else:
        app.config.from_object(ProdConf)
    
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'

    # REGISTER BP
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app


