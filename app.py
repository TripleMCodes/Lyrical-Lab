from flask import Flask, render_template, request, Response, url_for, redirect
from flask_migrate import Migrate

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

import logging

logging.basicConfig(level=logging.DEBUG)

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://conor:02122020@localhost/lyrical_lab'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.secret_key = 'some key'


    db.init_app(app)

    login_manager = LoginManager()
    login_manager.init_app(app)

    from models import Users, Admin
    @login_manager.user_loader
    def load_user(user_id):
        # try to load regular user first
        user = Users.query.get(user_id)
        if user:
            return user
        # fallback to admin user
        return Admin.query.get(user_id)
    
    @login_manager.unauthorized_handler
    def unauthorized_callback():
        # redirect to the normal login page instead of signup
        return redirect(url_for('authen.login'))

    from application.routes import home
    from authentication.routes import authen
    from admin.routes import admin_bp
    app.register_blueprint(home)
    app.register_blueprint(authen)
    app.register_blueprint(admin_bp)
    

    migrate = Migrate(app, db)
    
    return app