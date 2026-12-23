from flask import Blueprint
from .health import health_bp
from .ipos import ipos_bp
from .users import users_bp
from .audit_logs import audit_logs_bp
from .financials import financials_bp
from .subscriptions import subscriptions_bp
from .gmp import gmp_bp
from .automation import automation_bp
from .notifications import notifications_bp
from .predictions import predictions_bp
from .reports import reports_bp

api_bp = Blueprint("api", __name__)
api_bp.register_blueprint(health_bp, url_prefix="/health")
api_bp.register_blueprint(ipos_bp, url_prefix="/ipos")
api_bp.register_blueprint(users_bp, url_prefix="/users")
api_bp.register_blueprint(audit_logs_bp, url_prefix="/audit-logs")
api_bp.register_blueprint(financials_bp, url_prefix="/financials")
api_bp.register_blueprint(subscriptions_bp, url_prefix="/subscriptions")
api_bp.register_blueprint(gmp_bp, url_prefix="/gmp")
api_bp.register_blueprint(automation_bp, url_prefix="/automation")
api_bp.register_blueprint(notifications_bp, url_prefix="/notifications")
api_bp.register_blueprint(predictions_bp, url_prefix="/predictions")
api_bp.register_blueprint(reports_bp, url_prefix="/reports")
