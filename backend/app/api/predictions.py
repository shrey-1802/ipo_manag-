from datetime import date
from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import IPO, FinancialStatement, SubscriptionRecord, GMPObservation, PredictionRun, AuditLog
from ..services.prediction import generate_prediction_payload, evaluate_historical_predictions

predictions_bp = Blueprint("predictions", __name__)


def _serialize_run(r: PredictionRun) -> dict:
    return {
        "id": r.id,
        "ipo_id": r.ipo_id,
        "stage": r.stage,
        "fundamental_score": r.fundamental_score,
        "bearish_price": r.bearish_price,
        "base_price": r.base_price,
        "bullish_price": r.bullish_price,
        "model_version": r.model_version,
        "inputs_snapshot": r.inputs_snapshot,
        "explanation": r.explanation,
        "created_at": r.created_at.isoformat(),
    }


@predictions_bp.get("/<int:ipo_id>")
def list_runs(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    runs = PredictionRun.query.filter_by(ipo_id=ipo_id).order_by(PredictionRun.created_at.desc()).all()
    return jsonify(
        {
            "ipo_id": ipo.id,
            "company_name": ipo.company_name,
            "actual_listing_price": ipo.actual_listing_price,
            "actual_listing_gain_pct": ipo.actual_listing_gain_pct,
            "runs": [_serialize_run(r) for r in runs],
        }
    )


@predictions_bp.post("/<int:ipo_id>/run")
def create_run(ipo_id: int):
    """Always append a new immutable PredictionRun — never overwrite historical snapshots."""
    ipo = IPO.query.get_or_404(ipo_id)
    data = request.get_json(silent=True) or {}
    stage = data.get("stage", "pre_open")

    financials = FinancialStatement.query.filter_by(ipo_id=ipo_id).all()
    subscriptions = SubscriptionRecord.query.filter_by(ipo_id=ipo_id).all()
    gmp_obs = GMPObservation.query.filter_by(ipo_id=ipo_id).all()

    payload = generate_prediction_payload(ipo, financials, subscriptions, gmp_obs, stage=stage)
    if not payload["can_predict"]:
        return jsonify({"error": payload["reason"]}), 400

    run = PredictionRun(
        ipo_id=ipo.id,
        stage=payload["stage"],
        fundamental_score=payload["fundamental_score"],
        bearish_price=payload["bearish_price"],
        base_price=payload["base_price"],
        bullish_price=payload["bullish_price"],
        model_version=payload["model_version"],
        inputs_snapshot=payload["inputs_snapshot"],
        explanation=payload["explanation"],
    )
    db.session.add(run)
    db.session.flush()
    db.session.add(
        AuditLog(
            action="create_prediction_run",
            entity_type="PredictionRun",
            entity_id=run.id,
            details={"ipo_id": ipo.id, "stage": stage, "base_price": run.base_price},
        )
    )
    db.session.commit()
    return jsonify(_serialize_run(run)), 201


@predictions_bp.post("/<int:ipo_id>/actuals")
def record_actuals(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    data = request.get_json(force=True) or {}
    actual_price = data.get("actual_listing_price")
    if actual_price is None or actual_price <= 0:
        return jsonify({"error": "actual_listing_price must be a positive number"}), 422

    ref_price = ipo.issue_price or ipo.price_band_high or ipo.price_band_low
    ipo.actual_listing_price = float(actual_price)
    if data.get("listing_date"):
        ipo.listing_date = date.fromisoformat(data["listing_date"])
    ipo.actual_listing_gain_pct = (
        round(((ipo.actual_listing_price - ref_price) / ref_price) * 100.0, 2)
        if (ref_price and ref_price > 0)
        else None
    )
    ipo.status = "listed"

    db.session.add(
        AuditLog(
            action="record_listing_actuals",
            entity_type="IPO",
            entity_id=ipo.id,
            details={
                "actual_listing_price": ipo.actual_listing_price,
                "actual_listing_gain_pct": ipo.actual_listing_gain_pct,
            },
        )
    )
    db.session.commit()
    return jsonify(
        {
            "ipo_id": ipo.id,
            "status": ipo.status,
            "actual_listing_price": ipo.actual_listing_price,
            "actual_listing_gain_pct": ipo.actual_listing_gain_pct,
        }
    )


@predictions_bp.get("/evaluation")
def get_evaluation():
    listed = IPO.query.filter(IPO.actual_listing_price.isnot(None)).all()
    runs_with_actuals = []
    for ipo in listed:
        latest_run = (
            PredictionRun.query.filter_by(ipo_id=ipo.id)
            .order_by(PredictionRun.created_at.desc())
            .first()
        )
        if latest_run:
            runs_with_actuals.append((latest_run, ipo))
    return jsonify(evaluate_historical_predictions(runs_with_actuals))


@predictions_bp.get("/historical")
def list_historical():
    listed = IPO.query.filter(IPO.status == "listed").order_by(IPO.listing_date.desc()).all()
    return jsonify(
        [
            {
                "id": i.id,
                "company_name": i.company_name,
                "symbol": i.symbol,
                "issue_type": i.issue_type,
                "issue_price": i.issue_price or i.price_band_high,
                "listing_date": i.listing_date.isoformat() if i.listing_date else None,
                "actual_listing_price": i.actual_listing_price,
                "actual_listing_gain_pct": i.actual_listing_gain_pct,
            }
            for i in listed
        ]
    )
