from flask import Flask, render_template, request, Response, url_for, redirect
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
import logging

logging.basicConfig(level=logging.DEBUG)

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://conor:02122020@localhost/llapp'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


    db.init_app(app)

    from application.routes import home
    # from application.routes import app_routes
    app.register_blueprint(home)
    

    migrate = Migrate(app, db)
    
    return app