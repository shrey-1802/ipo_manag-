from datetime import date
from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import IPO, SubscriptionRecord, AnchorAllocation, AuditLog

subscriptions_bp = Blueprint("subscriptions", __name__)


@subscriptions_bp.get("/<int:ipo_id>")
def list_subscriptions(ipo_id: int):
    IPO.query.get_or_404(ipo_id)
    rows = (
        SubscriptionRecord.query.filter_by(ipo_id=ipo_id)
        .order_by(SubscriptionRecord.observed_at.desc())
        .all()
    )
    records = [
        {
            "id": r.id,
            "ipo_id": r.ipo_id,
            "observed_at": r.observed_at.isoformat(),
            "qib_times": r.qib_times,
            "nii_times": r.nii_times,
            "retail_times": r.retail_times,
            "employee_times": r.employee_times,
            "shareholder_times": r.shareholder_times,
            "total_times": r.total_times,
            "source": r.source,
            "is_final": r.is_final,
        }
        for r in rows
    ]

    # Compute momentum only when at least 2 observations exist with valid total_times
    momentum = None
    if len(rows) >= 2 and rows[0].total_times is not None and rows[1].total_times is not None:
        delta = round(rows[0].total_times - rows[1].total_times, 2)
        momentum = {
            "total_delta_times": delta,
            "from_observed_at": rows[1].observed_at.isoformat(),
            "to_observed_at": rows[0].observed_at.isoformat(),
        }

    return jsonify({"ipo_id": ipo_id, "records": records, "momentum": momentum})


@subscriptions_bp.post("/<int:ipo_id>")
def add_subscription(ipo_id: int):
    IPO.query.get_or_404(ipo_id)
    data = request.get_json(force=True) or {}

    record = SubscriptionRecord(
        ipo_id=ipo_id,
        qib_times=data.get("qib_times"),
        nii_times=data.get("nii_times"),
        retail_times=data.get("retail_times"),
        employee_times=data.get("employee_times"),
        shareholder_times=data.get("shareholder_times"),
        total_times=data.get("total_times"),
        source=(data.get("source") or "Manual Entry").strip(),
        is_final=bool(data.get("is_final", False)),
    )
    db.session.add(record)
    db.session.flush()
    db.session.add(
        AuditLog(
            action="add_subscription",
            entity_type="SubscriptionRecord",
            entity_id=record.id,
            details={"ipo_id": ipo_id, "total_times": record.total_times, "source": record.source},
        )
    )
    db.session.commit()
    return jsonify({"id": record.id, "ipo_id": ipo_id, "total_times": record.total_times}), 201


@subscriptions_bp.get("/<int:ipo_id>/anchors")
def list_anchors(ipo_id: int):
    IPO.query.get_or_404(ipo_id)
    rows = AnchorAllocation.query.filter_by(ipo_id=ipo_id).order_by(AnchorAllocation.amount_cr.desc()).all()
    return jsonify(
        [
            {
                "id": r.id,
                "ipo_id": r.ipo_id,
                "investor_name": r.investor_name,
                "shares_allocated": r.shares_allocated,
                "amount_cr": r.amount_cr,
                "allocation_pct": r.allocation_pct,
                "lock_in_end_date": r.lock_in_end_date.isoformat() if r.lock_in_end_date else None,
                "source": r.source,
            }
            for r in rows
        ]
    )


@subscriptions_bp.post("/<int:ipo_id>/anchors")
def add_anchor(ipo_id: int):
    IPO.query.get_or_404(ipo_id)
    data = request.get_json(force=True) or {}
    name = (data.get("investor_name") or "").strip()
    if not name:
        return jsonify({"error": "investor_name is required"}), 422

    lock_in = data.get("lock_in_end_date")
    lock_in_date = date.fromisoformat(lock_in) if lock_in else None

    row = AnchorAllocation(
        ipo_id=ipo_id,
        investor_name=name,
        shares_allocated=data.get("shares_allocated"),
        amount_cr=data.get("amount_cr"),
        allocation_pct=data.get("allocation_pct"),
        lock_in_end_date=lock_in_date,
        source=(data.get("source") or "Exchange Filing").strip(),
    )
    db.session.add(row)
    db.session.commit()
    return jsonify({"id": row.id, "investor_name": row.investor_name}), 201
