import os
from datetime import datetime, timezone
from celery import Celery
from .services.gmp_intel import STALE_THRESHOLD_HOURS


def make_celery() -> Celery:
    broker = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
    backend = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")
    celery = Celery("ipo_intelligence", broker=broker, backend=backend)
    celery.conf.beat_schedule = {
        "check-gmp-staleness-hourly": {
            "task": "app.tasks.flag_stale_gmp_observations",
            "schedule": 3600.0,
        },
    }
    return celery


celery_app = make_celery()


@celery_app.task(name="app.tasks.flag_stale_gmp_observations")
def flag_stale_gmp_observations() -> dict:
    """Flag GMP observations older than STALE_THRESHOLD_HOURS and record notification if needed."""
    from . import create_app
    from .extensions import db
    from .models import GMPObservation, AutomationJob, Notification

    app = create_app()
    with app.app_context():
        now = datetime.now(timezone.utc)
        obs_list = GMPObservation.query.filter_by(is_stale=False).all()
        flagged = 0
        for obs in obs_list:
            ts = obs.observed_at if obs.observed_at.tzinfo else obs.observed_at.replace(tzinfo=timezone.utc)
            if (now - ts).total_seconds() / 3600.0 > STALE_THRESHOLD_HOURS:
                obs.is_stale = True
                flagged += 1

        if flagged > 0:
            db.session.add(
                Notification(
                    category="stale_data",
                    severity="warning",
                    title="Stale GMP observations detected",
                    message=f"{flagged} GMP observation(s) exceeded the {STALE_THRESHOLD_HOURS}h freshness window.",
                    dedup_key="gmp-stale-batch",
                )
            )

        job = AutomationJob.query.filter_by(job_name="GMP Staleness Check").first()
        if job:
            job.last_status = "success"
            job.last_run_at = now
            job.records_processed = flagged
        db.session.commit()
        return {"flagged": flagged, "checked_at": now.isoformat()}
