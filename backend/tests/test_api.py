def test_health_endpoint(client):
    res = client.get("/api/v1/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_full_ipo_lifecycle(client):
    # Stage 1: Create IPO
    create_res = client.post(
        "/api/v1/ipos",
        json={
            "company_name": "Acme Tech India Ltd",
            "symbol": "ACMETECH",
            "sector": "Technology",
            "industry": "Software",
            "issue_type": "Mainboard",
            "price_band_low": 95,
            "price_band_high": 100,
            "lot_size": 150,
            "total_issue_size_cr": 500,
            "open_date": "2026-01-10",
            "close_date": "2026-01-12",
            "listing_date": "2026-01-18",
        },
    )
    assert create_res.status_code == 201
    ipo = create_res.get_json()
    ipo_id = ipo["id"]
    assert ipo["data_completeness_pct"] == 100.0

    # Approve IPO
    approve_res = client.post(f"/api/v1/ipos/{ipo_id}/approve")
    assert approve_res.status_code == 200
    assert approve_res.get_json()["is_approved"] is True

    # Add financials & check valuation
    fin_res = client.post(
        f"/api/v1/financials/{ipo_id}",
        json={"fiscal_year": "FY25", "revenue_cr": 200, "pat_cr": 30, "eps": 5.0, "roe_pct": 18.0, "roce_pct": 20.0},
    )
    assert fin_res.status_code == 201
    val_res = client.get(f"/api/v1/financials/{ipo_id}/valuation?peer_pe=25")
    assert val_res.status_code == 200
    assert val_res.get_json()["fundamental_score"]["score"] is not None

    # Stage 2: Subscription & GMP conflict detection
    sub_res = client.post(
        f"/api/v1/subscriptions/{ipo_id}",
        json={"qib_times": 12.5, "nii_times": 8.0, "retail_times": 4.2, "total_times": 7.5, "source": "NSE"},
    )
    assert sub_res.status_code == 201

    g1 = client.post(f"/api/v1/gmp/{ipo_id}", json={"source": "Feed A", "gmp_inr": 10})
    assert g1.status_code == 201
    g2 = client.post(f"/api/v1/gmp/{ipo_id}", json={"source": "Feed B", "gmp_inr": 40})
    assert g2.status_code == 201
    assert g2.get_json()["has_conflict"] is True

    # Conflict notification should have been created
    notifs = client.get("/api/v1/notifications").get_json()
    assert any(n["category"] == "conflict" for n in notifs)

    # Stage 3: Immutable prediction runs
    r1 = client.post(f"/api/v1/predictions/{ipo_id}/run", json={"stage": "pre_open"})
    r2 = client.post(f"/api/v1/predictions/{ipo_id}/run", json={"stage": "pre_listing"})
    assert r1.status_code == 201
    assert r2.status_code == 201
    runs = client.get(f"/api/v1/predictions/{ipo_id}").get_json()["runs"]
    assert len(runs) == 2

    # Stage 4: Record actuals & evaluate
    act = client.post(
        f"/api/v1/predictions/{ipo_id}/actuals",
        json={"actual_listing_price": 122.0, "listing_date": "2026-01-18"},
    )
    assert act.status_code == 200
    assert act.get_json()["actual_listing_gain_pct"] == 22.0

    eval_data = client.get("/api/v1/predictions/evaluation").get_json()
    assert eval_data["sample_size"] == 1
    assert eval_data["sufficient_for_ml"] is False

    # Research report (JSON & Markdown)
    rep_json = client.get(f"/api/v1/reports/{ipo_id}")
    assert rep_json.status_code == 200
    rep_md = client.get(f"/api/v1/reports/{ipo_id}?format=markdown")
    assert rep_md.status_code == 200
    assert b"Acme Tech India Ltd" in rep_md.data
