import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()


def _default_database_uri() -> str:
    url = os.getenv("DATABASE_URL")
    if url:
        # Normalize legacy postgres:// URLs for SQLAlchemy 2.x
        if url.startswith("postgres://"):
            return url.replace("postgres://", "postgresql://", 1)
        return url
    # Vercel serverless filesystem is read-only outside /tmp
    if os.getenv("VERCEL"):
        return "sqlite:////tmp/ipo_intelligence.db"
    return "sqlite:///ipo_intelligence.db"


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-prod")
    SQLALCHEMY_DATABASE_URI = _default_database_uri()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    RATELIMIT_STORAGE_URI = os.getenv("REDIS_URL", "memory://")
    JSON_SORT_KEYS = False
    PERMANENT_SESSION_LIFETIME = timedelta(hours=12)


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
}
