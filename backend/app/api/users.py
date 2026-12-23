from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from ..extensions import db
from ..models import User, AuditLog

users_bp = Blueprint("users", __name__)


@users_bp.get("")
def list_users():
    users = User.query.order_by(User.created_at.desc()).all()
    return jsonify(
        [
            {
                "id": u.id,
                "email": u.email,
                "full_name": u.full_name,
                "role": u.role,
                "is_active": u.is_active,
                "created_at": u.created_at.isoformat(),
            }
            for u in users
        ]
    )


@users_bp.post("")
def create_user():
    data = request.get_json(force=True) or {}
    email = (data.get("email") or "").strip().lower()
    full_name = (data.get("full_name") or "").strip()
    role = data.get("role", "analyst")
    password = data.get("password") or "changeme123"

    if not email or not full_name:
        return jsonify({"error": "email and full_name are required"}), 422
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "User with this email already exists"}), 409

    user = User(
        email=email,
        full_name=full_name,
        role=role,
        password_hash=generate_password_hash(password),
    )
    db.session.add(user)
    db.session.flush()
    db.session.add(
        AuditLog(action="create_user", entity_type="User", entity_id=user.id, details={"email": email, "role": role})
    )
    db.session.commit()
    return jsonify({"id": user.id, "email": user.email, "full_name": user.full_name, "role": user.role}), 201
