from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class IPOCreateSchema(BaseModel):
    company_name: str = Field(..., min_length=2, max_length=255)
    symbol: Optional[str] = Field(None, max_length=32)
    sector: Optional[str] = Field(None, max_length=120)
    industry: Optional[str] = Field(None, max_length=120)
    issue_type: str = Field(default="Mainboard")
    status: str = Field(default="draft")

    price_band_low: Optional[float] = Field(None, ge=0)
    price_band_high: Optional[float] = Field(None, ge=0)
    issue_price: Optional[float] = Field(None, ge=0)
    lot_size: Optional[int] = Field(None, ge=1)
    total_issue_size_cr: Optional[float] = Field(None, ge=0)
    fresh_issue_cr: Optional[float] = Field(None, ge=0)
    ofs_cr: Optional[float] = Field(None, ge=0)

    open_date: Optional[date] = None
    close_date: Optional[date] = None
    allotment_date: Optional[date] = None
    listing_date: Optional[date] = None


class IPOUpdateSchema(IPOCreateSchema):
    company_name: Optional[str] = Field(None, min_length=2, max_length=255)


class IPOResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    company_name: str
    symbol: Optional[str] = None
    sector: Optional[str] = None
    industry: Optional[str] = None
    issue_type: str
    status: str
    price_band_low: Optional[float] = None
    price_band_high: Optional[float] = None
    issue_price: Optional[float] = None
    lot_size: Optional[int] = None
    total_issue_size_cr: Optional[float] = None
    fresh_issue_cr: Optional[float] = None
    ofs_cr: Optional[float] = None
    open_date: Optional[date] = None
    close_date: Optional[date] = None
    allotment_date: Optional[date] = None
    listing_date: Optional[date] = None
    actual_listing_price: Optional[float] = None
    actual_listing_gain_pct: Optional[float] = None
    is_approved: bool
    data_completeness_pct: float
    created_at: datetime
    updated_at: datetime
