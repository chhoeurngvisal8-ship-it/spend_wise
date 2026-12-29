import os
from datetime import date

from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import CSRFProtect

from config import Config

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()


def create_app(config_class=Config):
    """Application factory: builds and returns a configured Flask app."""
    app = Flask(__name__, instance_relative_config=True)
        # Vercel's project folder is read-only; only /tmp is writable
    instance_path = "/tmp/instance" if os.environ.get("VERCEL") else None
    app = Flask(__name__, instance_path=instance_path, instance_relative_config=True)
    if not app.config["SECRET_KEY"]:
        raise RuntimeError("SECRET_KEY is missing. Create your .env file first.")
    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    from app.routes import main
    app.register_blueprint(main)

    @app.context_processor
    def shared_values():
        return {"today": date.today()}

    return app
