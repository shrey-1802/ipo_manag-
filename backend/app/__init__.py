import os
from flask import Flask
from .config import config_by_name
from .extensions import db, migrate, cors, limiter


def create_app(config_name: str | None = None) -> Flask:
    env = config_name or os.getenv("FLASK_ENV", "development")
    app = Flask(__name__)
    app.config.from_object(config_by_name.get(env, config_by_name["development"]))

    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})
    limiter.init_app(app)

    from . import models  # noqa: F401
    from .api import api_bp

    app.register_blueprint(api_bp, url_prefix="/api/v1")

    return app
