from datetime import datetime, timezone
from statistics import mean, median
from typing import Sequence
from ..models import IPO, GMPObservation

STALE_THRESHOLD_HOURS = 12
CONFLICT_SPREAD_PCT = 15.0  # Flag disagreement if sources diverge by >= 15% relative to issue price or ₹


def compute_gmp_summary(ipo: IPO, observations: Sequence[GMPObservation]) -> dict:
    """Compute transparent GMP statistics without silently combining conflicting sources."""
    ref_price = ipo.issue_price or ipo.price_band_high or ipo.price_band_low

    if not observations:
        return {
            "available": False,
            "status": "Not Available",
            "issue_price_ref": ref_price,
            "observation_count": 0,
            "latest_per_source": [],
            "stats": None,
            "has_conflict": False,
            "has_stale": False,
            "disclaimer": "No valid GMP observation recorded. Never fabricated or inferred.",
        }

    now = datetime.now(timezone.utc)
    sorted_obs = sorted(observations, key=lambda o: o.observed_at, reverse=True)

    latest_by_source: dict[str, GMPObservation] = {}
    has_stale = False
    for obs in sorted_obs:
        obs_ts = obs.observed_at
        if obs_ts.tzinfo is None:
            obs_ts = obs_ts.replace(tzinfo=timezone.utc)
        age_hours = (now - obs_ts).total_seconds() / 3600.0
        if age_hours > STALE_THRESHOLD_HOURS or obs.is_stale:
            has_stale = True
        if obs.source not in latest_by_source:
            latest_by_source[obs.source] = obs

    latest_values = [o.gmp_inr for o in latest_by_source.values() if o.gmp_inr is not None]
    has_conflict = False
    spread_inr = None
    spread_pct = None

    if len(latest_values) >= 2:
        spread_inr = round(max(latest_values) - min(latest_values), 2)
        if ref_price and ref_price > 0:
            spread_pct = round((spread_inr / ref_price) * 100.0, 2)
            has_conflict = spread_pct >= CONFLICT_SPREAD_PCT
        else:
            avg_val = mean(latest_values)
            has_conflict = avg_val > 0 and (spread_inr / avg_val) * 100.0 >= CONFLICT_SPREAD_PCT

    latest_per_source = []
    for source, obs in latest_by_source.items():
        obs_ts = obs.observed_at
        if obs_ts.tzinfo is None:
            obs_ts = obs_ts.replace(tzinfo=timezone.utc)
        age_hours = round((now - obs_ts).total_seconds() / 3600.0, 1)
        implied_price = (
            round(ref_price + obs.gmp_inr, 2) if (ref_price is not None and obs.gmp_inr is not None) else None
        )
        gmp_pct = (
            round((obs.gmp_inr / ref_price) * 100.0, 2)
            if (ref_price and ref_price > 0 and obs.gmp_inr is not None)
            else obs.gmp_pct
        )
        latest_per_source.append(
            {
                "id": obs.id,
                "source": source,
                "gmp_inr": obs.gmp_inr,
                "gmp_pct": gmp_pct,
                "implied_listing_price": implied_price,
                "confidence": obs.confidence,
                "is_verified": obs.is_verified,
                "is_stale": obs.is_stale or age_hours > STALE_THRESHOLD_HOURS,
                "is_conflicting": has_conflict or obs.is_conflicting,
                "age_hours": age_hours,
                "observed_at": obs.observed_at.isoformat(),
            }
        )

    stats = None
    if latest_values:
        med_val = round(median(latest_values), 2)
        mean_val = round(mean(latest_values), 2)
        stats = {
            "min_inr": round(min(latest_values), 2),
            "max_inr": round(max(latest_values), 2),
            "median_inr": med_val,
            "mean_inr": mean_val,
            "spread_inr": spread_inr,
            "spread_pct": spread_pct,
            "median_implied_price": round(ref_price + med_val, 2) if ref_price else None,
            "median_gmp_pct": round((med_val / ref_price) * 100.0, 2) if (ref_price and ref_price > 0) else None,
        }

    return {
        "available": True,
        "status": "Conflicting Sources" if has_conflict else ("Stale" if has_stale else "Observed"),
        "issue_price_ref": ref_price,
        "observation_count": len(observations),
        "source_count": len(latest_by_source),
        "latest_per_source": latest_per_source,
        "stats": stats,
        "has_conflict": has_conflict,
        "has_stale": has_stale,
        "disclaimer": "Quote-derived implied listing price is not a guaranteed listing price. Conflicting sources are flagged, not silently merged.",
    }
