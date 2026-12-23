from flask import Blueprint
from .health import health_bp
from .ipos import ipos_bp
from .users import users_bp
from .audit_logs import audit_logs_bp
from .financials import financials_bp

api_bp = Blueprint("api", __name__)
api_bp.register_blueprint(health_bp, url_prefix="/health")
api_bp.register_blueprint(ipos_bp, url_prefix="/ipos")
api_bp.register_blueprint(users_bp, url_prefix="/users")
api_bp.register_blueprint(audit_logs_bp, url_prefix="/audit-logs")
api_bp.register_blueprint(financials_bp, url_prefix="/financials")
