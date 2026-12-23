from typing import Sequence
from ..models import IPO, FinancialStatement


def calculate_fundamental_score(financials: Sequence[FinancialStatement]) -> dict:
    """Calculate an explainable 0-100 fundamental quality score from financial statements."""
    if not financials:
        return {
            "score": None,
            "grade": "Not Available",
            "breakdown": [],
            "note": "No financial statements recorded yet.",
        }

    latest = sorted(financials, key=lambda f: f.fiscal_year)[-1]
    breakdown = []
    score = 0.0

    # 1. Profitability (PAT > 0) - up to 30 pts
    if latest.pat_cr is not None:
        pts = 30.0 if latest.pat_cr > 0 else 5.0
        score += pts
        breakdown.append({"metric": "Profitability (PAT)", "value": latest.pat_cr, "points": pts, "max": 30})

    # 2. ROE (%) - up to 25 pts
    if latest.roe_pct is not None:
        pts = min(25.0, max(0.0, (latest.roe_pct / 20.0) * 25.0))
        score += pts
        breakdown.append({"metric": "ROE (%)", "value": latest.roe_pct, "points": round(pts, 1), "max": 25})

    # 3. ROCE (%) - up to 25 pts
    if latest.roce_pct is not None:
        pts = min(25.0, max(0.0, (latest.roce_pct / 20.0) * 25.0))
        score += pts
        breakdown.append({"metric": "ROCE (%)", "value": latest.roce_pct, "points": round(pts, 1), "max": 25})

    # 4. Leverage (Debt / Net Worth) - up to 20 pts
    if latest.total_debt_cr is not None and latest.net_worth_cr and latest.net_worth_cr > 0:
        de_ratio = latest.total_debt_cr / latest.net_worth_cr
        pts = 20.0 if de_ratio <= 0.5 else (12.0 if de_ratio <= 1.0 else 5.0)
        score += pts
        breakdown.append({"metric": "Debt/Equity", "value": round(de_ratio, 2), "points": pts, "max": 20})

    final_score = round(score, 1)
    grade = "A" if final_score >= 75 else ("B" if final_score >= 55 else ("C" if final_score >= 35 else "D"))
    return {"score": final_score, "grade": grade, "breakdown": breakdown, "fiscal_year": latest.fiscal_year}


def generate_valuation_scenarios(ipo: IPO, financials: Sequence[FinancialStatement], peer_pe: float = 25.0) -> dict:
    """Generate theoretical Bearish / Base / Bullish listing scenarios."""
    base_price = ipo.price_band_high or ipo.issue_price or ipo.price_band_low
    if not base_price:
        return {"available": False, "note": "Price band or issue price is required for valuation scenarios."}

    latest = sorted(financials, key=lambda f: f.fiscal_year)[-1] if financials else None
    implied_pe = round(base_price / latest.eps, 2) if (latest and latest.eps and latest.eps > 0) else None

    # Theoretical multipliers around issue price & peer P/E
    pe_factor = (peer_pe / implied_pe) if (implied_pe and implied_pe > 0) else 1.0
    pe_factor = max(0.75, min(1.35, pe_factor))

    bearish = round(base_price * 0.92, 2)
    base = round(base_price * pe_factor, 2)
    bullish = round(base * 1.18, 2)

    return {
        "available": True,
        "issue_price_ref": base_price,
        "implied_pe": implied_pe,
        "peer_pe_used": peer_pe,
        "scenarios": {
            "bearish": {"price": bearish, "gain_pct": round(((bearish - base_price) / base_price) * 100, 1)},
            "base": {"price": base, "gain_pct": round(((base - base_price) / base_price) * 100, 1)},
            "bullish": {"price": bullish, "gain_pct": round(((bullish - base_price) / base_price) * 100, 1)},
        },
        "disclaimer": "Theoretical valuation scenario only — distinct from actual GMP.",
    }
