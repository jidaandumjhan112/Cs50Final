from flask import Flask
from config import Config

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Register Blueprints
    from app.routes import home, learn, half_adder, quiz, progress
    
    app.register_blueprint(home.bp)
    app.register_blueprint(learn.bp)
    app.register_blueprint(half_adder.bp)
    app.register_blueprint(quiz.bp)
    app.register_blueprint(progress.bp)

    return app

import sqlite3
from flask import g

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect('site.db')
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

