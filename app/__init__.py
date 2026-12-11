from flask import Flask
from .db import init_db

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # Initialise database (create tables if missing)
    init_db(app)

    from .routes import main_bp
    app.register_blueprint(main_bp)

    return app
