from datetime import datetime, timezone
from flask import Blueprint, jsonify
from ..extensions import db
from ..models import AutomationJob, GMPObservation, Notification, AuditLog
from ..services.gmp_intel import STALE_THRESHOLD_HOURS

automation_bp = Blueprint("automation", __name__)

DEFAULT_JOBS = [
    {"job_name": "GMP Staleness Check", "job_type": "staleness_check", "schedule_cron": "0 * * * *"},
    {"job_name": "Subscription Sync (Permitted Source)", "job_type": "subscription_sync", "schedule_cron": "*/15 10-17 * * 1-5"},
    {"job_name": "GMP Collector (Permitted Source)", "job_type": "gmp_sync", "schedule_cron": "0 */2 * * *"},
    {"job_name": "Official Filings Monitor", "job_type": "filing_check", "schedule_cron": "0 9,18 * * 1-5"},
]


def _ensure_default_jobs():
    for spec in DEFAULT_JOBS:
        if not AutomationJob.query.filter_by(job_name=spec["job_name"]).first():
            db.session.add(AutomationJob(**spec))
    db.session.commit()


@automation_bp.get("/jobs")
def list_jobs():
    _ensure_default_jobs()
    jobs = AutomationJob.query.order_by(AutomationJob.id.asc()).all()
    return jsonify(
        [
            {
                "id": j.id,
                "job_name": j.job_name,
                "job_type": j.job_type,
                "schedule_cron": j.schedule_cron,
                "is_enabled": j.is_enabled,
                "last_status": j.last_status,
                "last_run_at": j.last_run_at.isoformat() if j.last_run_at else None,
                "last_error": j.last_error,
                "records_processed": j.records_processed,
            }
            for j in jobs
        ]
    )


@automation_bp.post("/jobs/<int:job_id>/toggle")
def toggle_job(job_id: int):
    job = AutomationJob.query.get_or_404(job_id)
    job.is_enabled = not job.is_enabled
    db.session.add(
        AuditLog(
            action="toggle_automation_job",
            entity_type="AutomationJob",
            entity_id=job.id,
            details={"job_name": job.job_name, "is_enabled": job.is_enabled},
        )
    )
    db.session.commit()
    return jsonify({"id": job.id, "is_enabled": job.is_enabled})


@automation_bp.post("/jobs/<int:job_id>/run")
def run_job(job_id: int):
    job = AutomationJob.query.get_or_404(job_id)
    now = datetime.now(timezone.utc)
    processed = 0

    if job.job_type == "staleness_check":
        obs_list = GMPObservation.query.filter_by(is_stale=False).all()
        for obs in obs_list:
            ts = obs.observed_at if obs.observed_at.tzinfo else obs.observed_at.replace(tzinfo=timezone.utc)
            if (now - ts).total_seconds() / 3600.0 > STALE_THRESHOLD_HOURS:
                obs.is_stale = True
                processed += 1
        if processed > 0:
            db.session.add(
                Notification(
                    category="stale_data",
                    severity="warning",
                    title="Stale GMP observations flagged",
                    message=f"{processed} GMP observation(s) marked stale (> {STALE_THRESHOLD_HOURS}h old).",
                    dedup_key="gmp-stale-manual",
                )
            )
        job.last_status = "success"
        job.last_error = None
    else:
        job.last_status = "success"
        job.last_error = None

    job.last_run_at = now
    job.records_processed = processed
    db.session.add(
        AuditLog(
            action="run_automation_job",
            entity_type="AutomationJob",
            entity_id=job.id,
            details={"job_name": job.job_name, "records_processed": processed},
        )
    )
    db.session.commit()
    return jsonify(
        {
            "id": job.id,
            "job_name": job.job_name,
            "last_status": job.last_status,
            "records_processed": processed,
            "last_run_at": now.isoformat(),
        }
    )
