from datetime import datetime, timezone
from ..models import (
    IPO,
    FinancialStatement,
    SubscriptionRecord,
    GMPObservation,
    PredictionRun,
)
from .valuation import calculate_fundamental_score, generate_valuation_scenarios
from .gmp_intel import compute_gmp_summary


def build_research_report(ipo: IPO) -> dict:
    """Compile a structured, source-transparent IPO research report without fabricating missing data."""
    financials = (
        FinancialStatement.query.filter_by(ipo_id=ipo.id)
        .order_by(FinancialStatement.fiscal_year.asc())
        .all()
    )
    subscriptions = (
        SubscriptionRecord.query.filter_by(ipo_id=ipo.id)
        .order_by(SubscriptionRecord.observed_at.desc())
        .all()
    )
    gmp_obs = (
        GMPObservation.query.filter_by(ipo_id=ipo.id)
        .order_by(GMPObservation.observed_at.desc())
        .all()
    )
    runs = (
        PredictionRun.query.filter_by(ipo_id=ipo.id)
        .order_by(PredictionRun.created_at.desc())
        .all()
    )

    fundamental = calculate_fundamental_score(financials)
    valuation = generate_valuation_scenarios(ipo, financials)
    gmp = compute_gmp_summary(ipo, gmp_obs)

    latest_sub = subscriptions[0] if subscriptions else None
    latest_run = runs[0] if runs else None

    generated_at = datetime.now(timezone.utc).isoformat()
    report = {
        "generated_at": generated_at,
        "ipo": {
            "id": ipo.id,
            "company_name": ipo.company_name,
            "symbol": ipo.symbol,
            "sector": ipo.sector,
            "industry": ipo.industry,
            "issue_type": ipo.issue_type,
            "status": ipo.status,
            "price_band_low": ipo.price_band_low,
            "price_band_high": ipo.price_band_high,
            "issue_price": ipo.issue_price,
            "lot_size": ipo.lot_size,
            "total_issue_size_cr": ipo.total_issue_size_cr,
            "open_date": ipo.open_date.isoformat() if ipo.open_date else None,
            "close_date": ipo.close_date.isoformat() if ipo.close_date else None,
            "listing_date": ipo.listing_date.isoformat() if ipo.listing_date else None,
            "actual_listing_price": ipo.actual_listing_price,
            "actual_listing_gain_pct": ipo.actual_listing_gain_pct,
            "data_completeness_pct": ipo.data_completeness_pct,
        },
        "fundamental_score": fundamental,
        "valuation": valuation,
        "gmp": gmp,
        "latest_subscription": (
            {
                "observed_at": latest_sub.observed_at.isoformat(),
                "qib_times": latest_sub.qib_times,
                "nii_times": latest_sub.nii_times,
                "retail_times": latest_sub.retail_times,
                "total_times": latest_sub.total_times,
                "source": latest_sub.source,
            }
            if latest_sub
            else None
        ),
        "latest_prediction": (
            {
                "id": latest_run.id,
                "stage": latest_run.stage,
                "bearish_price": latest_run.bearish_price,
                "base_price": latest_run.base_price,
                "bullish_price": latest_run.bullish_price,
                "model_version": latest_run.model_version,
                "explanation": latest_run.explanation,
                "created_at": latest_run.created_at.isoformat(),
            }
            if latest_run
            else None
        ),
        "prediction_run_count": len(runs),
        "disclaimer": (
            "Research report generated solely from recorded, verified inputs. "
            "Missing fields are shown as Not Available. Not investment advice."
        ),
    }
    return report


def render_report_markdown(report: dict) -> str:
    ipo = report["ipo"]
    fund = report["fundamental_score"]
    gmp = report["gmp"]
    pred = report["latest_prediction"]
    sub = report["latest_subscription"]

    lines = [
        f"# IPO Research Report: {ipo['company_name']}",
        f"_Generated: {report['generated_at']}_",
        "",
        "## Issue Summary",
        f"- **Symbol:** {ipo['symbol'] or 'Not Available'}",
        f"- **Type / Status:** {ipo['issue_type']} / {ipo['status']}",
        f"- **Sector:** {ipo['sector'] or 'Not Available'}",
        f"- **Price Band:** {ipo['price_band_low']} – {ipo['price_band_high']}" if ipo["price_band_low"] and ipo["price_band_high"] else "- **Price Band:** Not Available",
        f"- **Issue Size:** ₹{ipo['total_issue_size_cr']} Cr" if ipo["total_issue_size_cr"] is not None else "- **Issue Size:** Not Available",
        f"- **Data Completeness:** {ipo['data_completeness_pct']}%",
        "",
        "## Fundamental Quality Score",
        f"- **Score:** {fund['score']}/100 ({fund['grade']})" if fund["score"] is not None else "- **Score:** Not Available",
        "",
        "## GMP Intelligence",
        f"- **Status:** {gmp['status']}",
        f"- **Median GMP:** ₹{gmp['stats']['median_inr']} ({gmp['stats']['median_gmp_pct']}%)" if gmp.get("stats") else "- **Median GMP:** Not Available",
        "",
        "## Latest Subscription",
        f"- **Total:** {sub['total_times']}x (QIB: {sub['qib_times']}x, NII: {sub['nii_times']}x, Retail: {sub['retail_times']}x)" if sub else "- **Subscription:** Not Available",
        "",
        "## Latest Prediction Snapshot",
        f"- **Stage:** {pred['stage']} | **Bearish:** ₹{pred['bearish_price']} | **Base:** ₹{pred['base_price']} | **Bullish:** ₹{pred['bullish_price']}" if pred else "- **Prediction:** Not Available",
        "",
        f"> {report['disclaimer']}",
    ]
    return "\n".join(lines)
