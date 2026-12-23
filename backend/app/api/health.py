from datetime import datetime, timezone
from flask import Blueprint, jsonify
from sqlalchemy import text
from ..extensions import db

health_bp = Blueprint("health", __name__)


@health_bp.get("")
def health_check():
    db_status = "ok"
    try:
        db.session.execute(text("SELECT 1"))
    except Exception as exc:
        db_status = f"error: {exc}"

    return jsonify(
        {
            "status": "ok" if db_status == "ok" else "degraded",
            "service": "ipo-intelligence-api",
            "database": db_status,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    ), (200 if db_status == "ok" else 503)
