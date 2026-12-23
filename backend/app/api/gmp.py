from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import IPO, GMPObservation, Notification, AuditLog
from ..services.gmp_intel import compute_gmp_summary

gmp_bp = Blueprint("gmp", __name__)


def _create_dedup_notification(ipo_id: int, category: str, severity: str, title: str, message: str, dedup_key: str):
    existing = Notification.query.filter_by(dedup_key=dedup_key, is_read=False).first()
    if existing:
        return
    db.session.add(
        Notification(
            ipo_id=ipo_id,
            category=category,
            severity=severity,
            title=title,
            message=message,
            dedup_key=dedup_key,
        )
    )


@gmp_bp.get("/<int:ipo_id>")
def get_gmp(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    source_filter = request.args.get("source", "").strip()
    query = GMPObservation.query.filter_by(ipo_id=ipo_id)
    if source_filter:
        query = query.filter(GMPObservation.source == source_filter)
    obs = query.order_by(GMPObservation.observed_at.desc()).all()

    summary = compute_gmp_summary(ipo, obs)
    history = [
        {
            "id": o.id,
            "observed_at": o.observed_at.isoformat(),
            "gmp_inr": o.gmp_inr,
            "gmp_pct": o.gmp_pct,
            "source": o.source,
            "confidence": o.confidence,
            "is_stale": o.is_stale,
            "is_conflicting": o.is_conflicting,
            "is_verified": o.is_verified,
            "notes": o.notes,
        }
        for o in obs
    ]
    return jsonify({"ipo_id": ipo.id, "company_name": ipo.company_name, "summary": summary, "history": history})


@gmp_bp.post("/<int:ipo_id>")
def add_gmp(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    data = request.get_json(force=True) or {}
    source = (data.get("source") or "").strip()
    if not source:
        return jsonify({"error": "source is required for GMP observations"}), 422

    gmp_inr = data.get("gmp_inr")
    ref_price = ipo.issue_price or ipo.price_band_high or ipo.price_band_low
    gmp_pct = (
        round((gmp_inr / ref_price) * 100.0, 2)
        if (gmp_inr is not None and ref_price and ref_price > 0)
        else data.get("gmp_pct")
    )

    obs = GMPObservation(
        ipo_id=ipo_id,
        gmp_inr=gmp_inr,
        gmp_pct=gmp_pct,
        source=source,
        confidence=data.get("confidence", "medium"),
        is_verified=bool(data.get("is_verified", False)),
        notes=data.get("notes"),
    )
    db.session.add(obs)
    db.session.flush()

    all_obs = GMPObservation.query.filter_by(ipo_id=ipo_id).all()
    summary = compute_gmp_summary(ipo, all_obs)
    if summary["has_conflict"]:
        obs.is_conflicting = True
        _create_dedup_notification(
            ipo_id=ipo_id,
            category="conflict",
            severity="warning",
            title=f"Conflicting GMP sources for {ipo.company_name}",
            message=f"Latest sources diverge by ₹{summary['stats']['spread_inr']} ({summary['stats']['spread_pct']}% of reference price).",
            dedup_key=f"gmp-conflict-{ipo_id}",
        )

    db.session.add(
        AuditLog(
            action="add_gmp_observation",
            entity_type="GMPObservation",
            entity_id=obs.id,
            details={"ipo_id": ipo_id, "source": source, "gmp_inr": gmp_inr, "conflict": summary["has_conflict"]},
        )
    )
    db.session.commit()
    return jsonify({"id": obs.id, "gmp_inr": obs.gmp_inr, "gmp_pct": obs.gmp_pct, "has_conflict": summary["has_conflict"]}), 201
