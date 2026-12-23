from flask import Blueprint, jsonify
from ..extensions import db
from ..models import Notification

notifications_bp = Blueprint("notifications", __name__)


@notifications_bp.get("")
def list_notifications():
    rows = Notification.query.order_by(Notification.created_at.desc()).limit(100).all()
    return jsonify(
        [
            {
                "id": n.id,
                "ipo_id": n.ipo_id,
                "category": n.category,
                "severity": n.severity,
                "title": n.title,
                "message": n.message,
                "is_read": n.is_read,
                "created_at": n.created_at.isoformat(),
            }
            for n in rows
        ]
    )


@notifications_bp.post("/<int:notif_id>/read")
def mark_read(notif_id: int):
    notif = Notification.query.get_or_404(notif_id)
    notif.is_read = True
    db.session.commit()
    return jsonify({"id": notif.id, "is_read": True})


@notifications_bp.post("/read-all")
def mark_all_read():
    Notification.query.filter_by(is_read=False).update({"is_read": True})
    db.session.commit()
    return jsonify({"status": "ok"})
