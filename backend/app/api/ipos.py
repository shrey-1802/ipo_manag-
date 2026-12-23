from flask import Blueprint, request, jsonify
from pydantic import ValidationError
from ..extensions import db
from ..models import IPO, AuditLog
from ..schemas.ipo import IPOCreateSchema, IPOUpdateSchema, IPOResponseSchema

ipos_bp = Blueprint("ipos", __name__)

COMPLETENESS_FIELDS = [
    "company_name",
    "symbol",
    "sector",
    "industry",
    "price_band_low",
    "price_band_high",
    "lot_size",
    "total_issue_size_cr",
    "open_date",
    "close_date",
    "listing_date",
]


def compute_completeness(ipo: IPO) -> float:
    filled = sum(1 for f in COMPLETENESS_FIELDS if getattr(ipo, f) is not None and getattr(ipo, f) != "")
    return round((filled / len(COMPLETENESS_FIELDS)) * 100.0, 1)


def log_audit(action: str, entity_id: int | None, details: dict | None = None):
    entry = AuditLog(action=action, entity_type="IPO", entity_id=entity_id, details=details)
    db.session.add(entry)


@ipos_bp.get("")
def list_ipos():
    status = request.args.get("status")
    search = request.args.get("q", "").strip()
    issue_type = request.args.get("issue_type")

    query = IPO.query
    if status:
        query = query.filter(IPO.status == status)
    if issue_type:
        query = query.filter(IPO.issue_type == issue_type)
    if search:
        query = query.filter(IPO.company_name.ilike(f"%{search}%"))

    items = query.order_by(IPO.updated_at.desc()).all()
    return jsonify([IPOResponseSchema.model_validate(i).model_dump(mode="json") for i in items])


@ipos_bp.post("")
def create_ipo():
    try:
        payload = IPOCreateSchema.model_validate(request.get_json(force=True) or {})
    except ValidationError as exc:
        return jsonify({"error": "Validation failed", "details": exc.errors()}), 422

    ipo = IPO(**payload.model_dump())
    ipo.data_completeness_pct = compute_completeness(ipo)
    db.session.add(ipo)
    db.session.flush()
    log_audit("create_ipo", ipo.id, {"company_name": ipo.company_name, "status": ipo.status})
    db.session.commit()
    return jsonify(IPOResponseSchema.model_validate(ipo).model_dump(mode="json")), 201


@ipos_bp.get("/<int:ipo_id>")
def get_ipo(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    return jsonify(IPOResponseSchema.model_validate(ipo).model_dump(mode="json"))


@ipos_bp.put("/<int:ipo_id>")
def update_ipo(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    try:
        payload = IPOUpdateSchema.model_validate(request.get_json(force=True) or {})
    except ValidationError as exc:
        return jsonify({"error": "Validation failed", "details": exc.errors()}), 422

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(ipo, key, value)
    ipo.data_completeness_pct = compute_completeness(ipo)
    log_audit("update_ipo", ipo.id, {"company_name": ipo.company_name, "completeness": ipo.data_completeness_pct})
    db.session.commit()
    return jsonify(IPOResponseSchema.model_validate(ipo).model_dump(mode="json"))


@ipos_bp.post("/<int:ipo_id>/approve")
def approve_ipo(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    if ipo.data_completeness_pct < 50.0:
        return jsonify({"error": "IPO must be at least 50% complete before approval"}), 400
    ipo.is_approved = True
    if ipo.status == "draft":
        ipo.status = "upcoming"
    log_audit("approve_ipo", ipo.id, {"status": ipo.status})
    db.session.commit()
    return jsonify(IPOResponseSchema.model_validate(ipo).model_dump(mode="json"))
