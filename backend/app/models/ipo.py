from datetime import datetime, timezone
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Boolean,
    DateTime,
    Date,
    Text,
    ForeignKey,
    JSON,
)
from sqlalchemy.orm import relationship
from ..extensions import db


def utcnow():
    return datetime.now(timezone.utc)


class User(db.Model):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    full_name = Column(String(150), nullable=False)
    role = Column(String(32), nullable=False, default="analyst")  # admin, analyst, viewer
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)


class IPO(db.Model):
    __tablename__ = "ipos"

    id = Column(Integer, primary_key=True)
    company_name = Column(String(255), nullable=False, index=True)
    symbol = Column(String(32), unique=True, nullable=True, index=True)
    sector = Column(String(120), nullable=True)
    industry = Column(String(120), nullable=True)
    issue_type = Column(String(32), nullable=False, default="Mainboard")  # Mainboard, SME
    status = Column(String(32), nullable=False, default="draft", index=True)  # draft, upcoming, open, closed, listed

    # Issue details
    price_band_low = Column(Float, nullable=True)
    price_band_high = Column(Float, nullable=True)
    issue_price = Column(Float, nullable=True)
    lot_size = Column(Integer, nullable=True)
    total_issue_size_cr = Column(Float, nullable=True)
    fresh_issue_cr = Column(Float, nullable=True)
    ofs_cr = Column(Float, nullable=True)

    # Key dates
    open_date = Column(Date, nullable=True)
    close_date = Column(Date, nullable=True)
    allotment_date = Column(Date, nullable=True)
    listing_date = Column(Date, nullable=True)

    # Post-listing actuals
    actual_listing_price = Column(Float, nullable=True)
    actual_listing_gain_pct = Column(Float, nullable=True)

    # Metadata & workflow
    is_approved = Column(Boolean, default=False, nullable=False)
    data_completeness_pct = Column(Float, default=0.0, nullable=False)
    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow, nullable=False)

    financials = relationship("FinancialStatement", back_populates="ipo", cascade="all, delete-orphan")
    subscriptions = relationship("SubscriptionRecord", back_populates="ipo", cascade="all, delete-orphan")
    gmp_observations = relationship("GMPObservation", back_populates="ipo", cascade="all, delete-orphan")
    prediction_runs = relationship("PredictionRun", back_populates="ipo", cascade="all, delete-orphan")


class FinancialStatement(db.Model):
    __tablename__ = "financial_statements"

    id = Column(Integer, primary_key=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id", ondelete="CASCADE"), nullable=False, index=True)
    fiscal_year = Column(String(16), nullable=False)  # e.g. FY24, FY25
    revenue_cr = Column(Float, nullable=True)
    ebitda_cr = Column(Float, nullable=True)
    pat_cr = Column(Float, nullable=True)
    net_worth_cr = Column(Float, nullable=True)
    total_debt_cr = Column(Float, nullable=True)
    eps = Column(Float, nullable=True)
    roe_pct = Column(Float, nullable=True)
    roce_pct = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)

    ipo = relationship("IPO", back_populates="financials")


class SubscriptionRecord(db.Model):
    __tablename__ = "subscription_records"

    id = Column(Integer, primary_key=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id", ondelete="CASCADE"), nullable=False, index=True)
    observed_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)
    qib_times = Column(Float, nullable=True)
    nii_times = Column(Float, nullable=True)
    retail_times = Column(Float, nullable=True)
    employee_times = Column(Float, nullable=True)
    shareholder_times = Column(Float, nullable=True)
    total_times = Column(Float, nullable=True)
    source = Column(String(120), nullable=True)
    is_final = Column(Boolean, default=False, nullable=False)

    ipo = relationship("IPO", back_populates="subscriptions")


class AnchorAllocation(db.Model):
    __tablename__ = "anchor_allocations"

    id = Column(Integer, primary_key=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id", ondelete="CASCADE"), nullable=False, index=True)
    investor_name = Column(String(255), nullable=False)
    shares_allocated = Column(Integer, nullable=True)
    amount_cr = Column(Float, nullable=True)
    allocation_pct = Column(Float, nullable=True)
    lock_in_end_date = Column(Date, nullable=True)
    source = Column(String(120), nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)


class GMPObservation(db.Model):
    __tablename__ = "gmp_observations"

    id = Column(Integer, primary_key=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id", ondelete="CASCADE"), nullable=False, index=True)
    observed_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)
    gmp_inr = Column(Float, nullable=True)
    gmp_pct = Column(Float, nullable=True)
    source = Column(String(120), nullable=False)
    confidence = Column(String(32), default="medium", nullable=False)
    is_stale = Column(Boolean, default=False, nullable=False)
    is_conflicting = Column(Boolean, default=False, nullable=False)
    is_verified = Column(Boolean, default=False, nullable=False)
    notes = Column(Text, nullable=True)

    ipo = relationship("IPO", back_populates="gmp_observations")


class PredictionRun(db.Model):
    __tablename__ = "prediction_runs"

    id = Column(Integer, primary_key=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id", ondelete="CASCADE"), nullable=False, index=True)
    stage = Column(String(32), nullable=False)  # pre_open, during_subscription, pre_listing
    fundamental_score = Column(Float, nullable=True)
    bearish_price = Column(Float, nullable=True)
    base_price = Column(Float, nullable=True)
    bullish_price = Column(Float, nullable=True)
    model_version = Column(String(64), nullable=False, default="v1.0-rule")
    inputs_snapshot = Column(JSON, nullable=True)
    explanation = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)

    ipo = relationship("IPO", back_populates="prediction_runs")


class AuditLog(db.Model):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    action = Column(String(64), nullable=False)
    entity_type = Column(String(64), nullable=False)
    entity_id = Column(Integer, nullable=True)
    details = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)


class AutomationJob(db.Model):
    __tablename__ = "automation_jobs"

    id = Column(Integer, primary_key=True)
    job_name = Column(String(120), unique=True, nullable=False, index=True)
    job_type = Column(String(64), nullable=False)  # subscription_sync, gmp_sync, staleness_check, filing_check
    schedule_cron = Column(String(64), nullable=True)
    is_enabled = Column(Boolean, default=True, nullable=False)
    last_status = Column(String(32), default="idle", nullable=False)  # idle, running, success, failed
    last_run_at = Column(DateTime(timezone=True), nullable=True)
    last_error = Column(Text, nullable=True)
    records_processed = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)


class Notification(db.Model):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)
    ipo_id = Column(Integer, ForeignKey("ipos.id", ondelete="SET NULL"), nullable=True, index=True)
    category = Column(String(64), nullable=False)  # conflict, stale_data, job_failed, data_change, info
    severity = Column(String(16), default="info", nullable=False)  # info, warning, critical
    title = Column(String(200), nullable=False)
    message = Column(Text, nullable=False)
    dedup_key = Column(String(160), nullable=True, index=True)
    is_read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), default=utcnow, nullable=False)
