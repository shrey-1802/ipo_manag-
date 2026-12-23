from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import IPO, FinancialStatement
from ..services.valuation import calculate_fundamental_score, generate_valuation_scenarios

financials_bp = Blueprint("financials", __name__)


@financials_bp.get("/<int:ipo_id>")
def get_financials(ipo_id: int):
    IPO.query.get_or_404(ipo_id)
    rows = FinancialStatement.query.filter_by(ipo_id=ipo_id).order_by(FinancialStatement.fiscal_year.asc()).all()
    return jsonify(
        [
            {
                "id": r.id,
                "ipo_id": r.ipo_id,
                "fiscal_year": r.fiscal_year,
                "revenue_cr": r.revenue_cr,
                "ebitda_cr": r.ebitda_cr,
                "pat_cr": r.pat_cr,
                "net_worth_cr": r.net_worth_cr,
                "total_debt_cr": r.total_debt_cr,
                "eps": r.eps,
                "roe_pct": r.roe_pct,
                "roce_pct": r.roce_pct,
            }
            for r in rows
        ]
    )


@financials_bp.post("/<int:ipo_id>")
def add_financial(ipo_id: int):
    IPO.query.get_or_404(ipo_id)
    data = request.get_json(force=True) or {}
    fy = (data.get("fiscal_year") or "").strip()
    if not fy:
        return jsonify({"error": "fiscal_year is required"}), 422

    row = FinancialStatement(
        ipo_id=ipo_id,
        fiscal_year=fy,
        revenue_cr=data.get("revenue_cr"),
        ebitda_cr=data.get("ebitda_cr"),
        pat_cr=data.get("pat_cr"),
        net_worth_cr=data.get("net_worth_cr"),
        total_debt_cr=data.get("total_debt_cr"),
        eps=data.get("eps"),
        roe_pct=data.get("roe_pct"),
        roce_pct=data.get("roce_pct"),
    )
    db.session.add(row)
    db.session.commit()
    return jsonify({"id": row.id, "fiscal_year": row.fiscal_year}), 201


@financials_bp.get("/<int:ipo_id>/valuation")
def get_valuation(ipo_id: int):
    ipo = IPO.query.get_or_404(ipo_id)
    peer_pe = float(request.args.get("peer_pe", 25.0))
    rows = FinancialStatement.query.filter_by(ipo_id=ipo_id).all()
    score = calculate_fundamental_score(rows)
    scenarios = generate_valuation_scenarios(ipo, rows, peer_pe=peer_pe)
    return jsonify({"ipo_id": ipo.id, "company_name": ipo.company_name, "fundamental_score": score, "valuation": scenarios})
