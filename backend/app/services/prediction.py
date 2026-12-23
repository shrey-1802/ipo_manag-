from math import sqrt
from typing import Sequence
from ..models import IPO, FinancialStatement, SubscriptionRecord, GMPObservation, PredictionRun
from .valuation import calculate_fundamental_score, generate_valuation_scenarios
from .gmp_intel import compute_gmp_summary

MODEL_VERSION = "v1.0-hybrid-rule"


def generate_prediction_payload(
    ipo: IPO,
    financials: Sequence[FinancialStatement],
    subscriptions: Sequence[SubscriptionRecord],
    gmp_obs: Sequence[GMPObservation],
    stage: str = "pre_open",
) -> dict:
    """Build an explainable, immutable listing prediction snapshot from currently available inputs."""
    ref_price = ipo.issue_price or ipo.price_band_high or ipo.price_band_low
    fund = calculate_fundamental_score(financials)
    val = generate_valuation_scenarios(ipo, financials)
    gmp = compute_gmp_summary(ipo, gmp_obs)

    latest_sub = (
        sorted(subscriptions, key=lambda s: s.observed_at, reverse=True)[0]
        if subscriptions
        else None
    )

    drivers: list[str] = []
    confidence_points = 0
    if fund["score"] is not None:
        confidence_points += 30
        drivers.append(f"Fundamental score {fund['score']}/100 ({fund['grade']})")
    if ref_price:
        confidence_points += 20
    if latest_sub and latest_sub.total_times is not None:
        confidence_points += 25
        drivers.append(f"Total subscription {latest_sub.total_times}x")
    if gmp["available"] and not gmp["has_conflict"] and not gmp["has_stale"]:
        confidence_points += 25
        drivers.append(f"Fresh GMP median ₹{gmp['stats']['median_inr']} ({gmp['stats']['median_gmp_pct']}%)")
    elif gmp["has_conflict"]:
        drivers.append("GMP sources conflict — excluded from primary anchor weight")
    elif gmp["has_stale"]:
        drivers.append("GMP observation is stale — reduced weight")

    if not ref_price:
        return {
            "can_predict": False,
            "reason": "Price band or issue price is required to generate a listing prediction.",
        }

    # Combine valuation base scenario, subscription demand, and non-conflicting fresh GMP
    base_price = val["scenarios"]["base"]["price"] if val.get("available") else ref_price
    weight_total = 0.50
    weighted_price = base_price * 0.50

    if latest_sub and latest_sub.total_times is not None:
        sub_mult = 1.0 + min(0.35, max(-0.08, (latest_sub.total_times - 1.0) * 0.015))
        sub_implied = ref_price * sub_mult
        weighted_price += sub_implied * 0.25
        weight_total += 0.25

    if gmp["available"] and gmp["stats"] and not gmp["has_conflict"] and not gmp["has_stale"]:
        gmp_implied = gmp["stats"]["median_implied_price"]
        if gmp_implied:
            weighted_price += gmp_implied * 0.25
            weight_total += 0.25

    final_base = round(weighted_price / weight_total, 2)
    uncertainty_pct = 0.18 if confidence_points < 50 else (0.12 if confidence_points < 75 else 0.08)
    bearish = round(final_base * (1.0 - uncertainty_pct), 2)
    bullish = round(final_base * (1.0 + uncertainty_pct), 2)
    expected_return_pct = round(((final_base - ref_price) / ref_price) * 100.0, 2)

    confidence_label = "High" if confidence_points >= 75 else ("Medium" if confidence_points >= 50 else "Low")

    snapshot = {
        "stage": stage,
        "issue_price_ref": ref_price,
        "fundamental_score": fund["score"],
        "valuation_base": val["scenarios"]["base"]["price"] if val.get("available") else None,
        "latest_subscription_total": latest_sub.total_times if latest_sub else None,
        "gmp_median_inr": gmp["stats"]["median_inr"] if gmp["stats"] else None,
        "gmp_has_conflict": gmp["has_conflict"],
        "gmp_has_stale": gmp["has_stale"],
        "expected_return_pct": expected_return_pct,
        "confidence": confidence_label,
        "confidence_score": confidence_points,
        "uncertainty_pct": round(uncertainty_pct * 100, 1),
        "drivers": drivers,
    }

    explanation = (
        f"Stage '{stage}' prediction using {MODEL_VERSION}. "
        f"Expected return {expected_return_pct}% vs reference price ₹{ref_price}. "
        f"Confidence: {confidence_label} ({confidence_points}/100). "
        + ("Drivers: " + "; ".join(drivers) + "." if drivers else "Limited inputs available.")
    )

    return {
        "can_predict": True,
        "stage": stage,
        "fundamental_score": fund["score"],
        "bearish_price": bearish,
        "base_price": final_base,
        "bullish_price": bullish,
        "model_version": MODEL_VERSION,
        "inputs_snapshot": snapshot,
        "explanation": explanation,
    }


def evaluate_historical_predictions(runs_with_actuals: list[tuple[PredictionRun, IPO]]) -> dict:
    """Compute MAE, RMSE, directional accuracy, and interval coverage on listed IPOs."""
    pairs = []
    for run, ipo in runs_with_actuals:
        ref = ipo.issue_price or ipo.price_band_high or ipo.price_band_low
        if ipo.actual_listing_price is None or run.base_price is None or not ref:
            continue
        err = run.base_price - ipo.actual_listing_price
        pred_pos = run.base_price >= ref
        actual_pos = ipo.actual_listing_price >= ref
        in_interval = (
            run.bearish_price is not None
            and run.bullish_price is not None
            and run.bearish_price <= ipo.actual_listing_price <= run.bullish_price
        )
        pairs.append(
            {
                "ipo_id": ipo.id,
                "company_name": ipo.company_name,
                "run_id": run.id,
                "stage": run.stage,
                "model_version": run.model_version,
                "issue_price_ref": ref,
                "predicted_base": run.base_price,
                "predicted_bearish": run.bearish_price,
                "predicted_bullish": run.bullish_price,
                "actual_listing_price": ipo.actual_listing_price,
                "actual_gain_pct": ipo.actual_listing_gain_pct,
                "error_inr": round(err, 2),
                "abs_error_inr": round(abs(err), 2),
                "direction_correct": pred_pos == actual_pos,
                "in_interval": in_interval,
            }
        )

    n = len(pairs)
    if n == 0:
        return {
            "sample_size": 0,
            "sufficient_for_ml": False,
            "metrics": None,
            "comparisons": [],
            "note": "No listed IPOs with both a prediction run and actual listing price yet. Do not train ML models without sufficient historical observations.",
        }

    mae = round(sum(p["abs_error_inr"] for p in pairs) / n, 2)
    rmse = round(sqrt(sum(p["error_inr"] ** 2 for p in pairs) / n), 2)
    dir_acc = round((sum(1 for p in pairs if p["direction_correct"]) / n) * 100.0, 1)
    coverage = round((sum(1 for p in pairs if p["in_interval"]) / n) * 100.0, 1)

    return {
        "sample_size": n,
        "sufficient_for_ml": n >= 30,
        "metrics": {
            "mae_inr": mae,
            "rmse_inr": rmse,
            "directional_accuracy_pct": dir_acc,
            "interval_coverage_pct": coverage,
        },
        "comparisons": pairs,
        "note": (
            "Sufficient sample for preliminary ML cross-validation."
            if n >= 30
            else f"Only {n} listed outcome(s) recorded (minimum 30 recommended before ML training/publishing)."
        ),
    }
