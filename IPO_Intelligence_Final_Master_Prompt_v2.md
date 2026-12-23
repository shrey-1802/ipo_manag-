# IPO INTELLIGENCE

## Final Complete Development Master Prompt

### Advanced Indian IPO Research, Valuation, GMP Intelligence, Live Data Automation & Listing Prediction Platform

> **Build objective:** Develop a professional, modular Indian IPO
> research platform that can analyse an IPO before subscription opens,
> continuously collect permitted updates, track actual GMP observations
> where legally and contractually permitted, recalculate listing
> scenarios when validated inputs change, and evaluate predictions
> against actual listing outcomes.

------------------------------------------------------------------------

# 1. Your Role

Act as a multidisciplinary senior engineering and financial research
team:

-   Senior software architect
-   Python Flask backend engineer
-   Vue.js frontend engineer
-   PostgreSQL database architect
-   Financial and equity research analyst
-   Quantitative researcher
-   Machine learning engineer
-   Data engineering and automation engineer
-   Cybersecurity engineer
-   UI/UX designer
-   QA and test automation engineer

Build the application named **IPO INTELLIGENCE**.

**Tagline:** Research. Analyse. Predict. Understand the Market.

Do not build a basic IPO listing website. Build a robust, explainable,
auditable research and prediction platform. Do not fabricate market
data, GMP, subscription figures, financial information, sources, or
model accuracy.

# 2. Core Product Objectives

The platform must support four stages of an IPO lifecycle.

## Stage 1 --- Before subscription opens

-   Create an IPO record from available information.
-   Analyse company financial statements and business quality.
-   Calculate IPO valuation and compare listed peers.
-   Evaluate issue structure, promoter holding and risks.
-   Calculate an explainable fundamental quality score.
-   Generate theoretical valuation and bearish/base/bullish listing
    scenarios.
-   Assess market conditions and historical comparable IPOs.
-   Show actual GMP as **Not Available** if no valid observation exists.
-   Clearly distinguish theoretical listing scenarios from actual GMP.

## Stage 2 --- During subscription

-   Track official subscription data when an authorised source is
    available.
-   Track QIB, NII, retail and other applicable categories.
-   Record anchor allocation information.
-   Collect permitted GMP observations, where lawful and contractually
    permitted.
-   Detect changes, stale observations and conflicting source values.
-   Recalculate eligible analysis and preserve earlier prediction
    snapshots.

## Stage 3 --- Before listing

-   Incorporate the latest verified information.
-   Analyse final subscription figures and eligible GMP observations.
-   Generate a final pre-listing scenario with uncertainty ranges.
-   Compare all previous prediction snapshots.

## Stage 4 --- After listing

-   Record actual listing price and listing date.
-   Calculate actual listing return.
-   Compare predicted and actual performance.
-   Calculate model errors and calibration.
-   Add verified outcomes to historical datasets.
-   Evaluate model performance and monitor drift.

Never rewrite historical predictions when new information arrives.
Create a new prediction run.

# 3. Technology Stack

Use the following stack unless the existing repository has a justified,
working alternative. Inspect the repository before changing it.

## Frontend

-   Vue 3
-   Vite
-   TypeScript
-   Vue Router
-   Pinia
-   Tailwind CSS
-   Axios
-   Apache ECharts or Chart.js
-   Lucide icons

## Backend

-   Python 3
-   Flask
-   Flask REST API
-   Flask-SQLAlchemy
-   Flask-Migrate
-   SQLAlchemy
-   Pydantic for request and data validation
-   Flask-Limiter

## Database and background jobs

-   PostgreSQL
-   Redis
-   Celery
-   Celery Beat
-   WebSockets using Flask-SocketIO or a compatible implementation

## Analytics and machine learning

-   NumPy
-   Pandas
-   SciPy
-   Scikit-learn
-   XGBoost, only when justified by sufficient data
-   Statsmodels

## Document processing

-   PyMuPDF
-   pdfplumber
-   Camelot
-   OCR fallback for scanned documents

## Testing and deployment

-   Pytest
-   Vitest
-   Vue Test Utils
-   Playwright
-   Docker and Docker Compose where useful
-   Environment-based local and production configuration

The app must run locally with documented setup steps and support
production deployment. Never commit secrets.

# 4. UI/UX and Navigation

Create a premium, institutional-style financial research terminal.

## Design requirements

-   Modern professional dark theme with optional light theme.
-   Responsive desktop, tablet and mobile layouts.
-   Consistent typography, spacing and colour semantics.
-   Clear distinction between positive, negative, neutral, estimated and
    unavailable data.
-   Accessible contrast and keyboard navigation.
-   Search, sorting, filtering and pagination.
-   Loading skeletons, empty states and actionable error messages.
-   Interactive charts with source and timestamp context.
-   No misleading live indicators when data is stale.

## Main navigation

1.  Dashboard
2.  IPO Explorer
3.  IPO Calendar
4.  Add IPO
5.  Company Research
6.  Financial Analysis
7.  Valuation Engine
8.  GMP Intelligence
9.  Listing Prediction
10. Subscription Tracker
11. Historical IPOs
12. Backtesting
13. Research Reports
14. Watchlist
15. Notifications
16. Model Monitoring
17. Automation Control Centre
18. User Management
19. Admin Settings
20. Audit Logs

# 5. Admin Panel --- Complete IPO Data Entry System

This is a foundational module. An Admin must be able to create an IPO
before subscription opens, enter partial information, save drafts,
validate data, approve it and generate an initial analysis.

Use a multi-section form with clear required, optional, missing,
unverified and approved states. Support autosave or explicit draft save.
Do not block partial saving merely because future information is
unavailable.

## Section A --- IPO basic information

Fields:

-   Company name
-   CIN, where available
-   IPO name
-   Sector
-   Industry
-   Sub-industry
-   Company website
-   Incorporation date
-   Registered office
-   Business description
-   Main business activities
-   IPO type: Mainboard or SME
-   Exchange
-   Issue opening date
-   Issue closing date
-   Allotment date
-   Refund date
-   Listing date
-   IPO status

## Section B --- Issue details

Fields:

-   Lower price band
-   Upper price band
-   Face value
-   Total issue size
-   Fresh issue amount
-   Offer for Sale amount
-   Fresh issue shares
-   OFS shares
-   Total shares offered
-   Lot size
-   Retail allocation
-   QIB allocation
-   NII allocation
-   Employee allocation
-   Shareholder allocation, where applicable

Calculate and validate:

-   Total issue size = fresh issue amount + OFS amount.
-   Minimum application investment = upper price band × lot size,
    subject to the applicable lot and category rules.
-   Share counts and issue amounts should reconcile where source
    information permits.

Flag discrepancies; never silently alter supplied figures.

## Section C --- Financial information

Allow at least three financial years and latest available interim
periods.

For each period collect:

-   Revenue
-   EBITDA
-   EBIT
-   PAT
-   Basic EPS
-   Diluted EPS
-   Total assets
-   Total liabilities
-   Total debt
-   Net worth / shareholders' equity
-   Operating cash flow
-   Investing cash flow
-   Financing cash flow
-   Capital expenditure
-   Current assets
-   Current liabilities
-   Interest expense
-   Cash and cash equivalents

Support standalone and consolidated statements separately.

Allow input units such as rupees, lakhs and crores, but normalise stored
amounts into a consistent base unit. Store original value and original
unit for traceability.

For every financial figure store:

-   Financial period
-   Reporting date
-   Standalone/consolidated basis
-   Original value and unit
-   Normalised value and unit
-   Source and document
-   Page reference, where available
-   Verification status
-   Reviewer and review timestamp

## Section D --- Post-IPO capital structure

Collect:

-   Pre-IPO outstanding shares
-   Fresh issue shares
-   OFS shares
-   Post-IPO outstanding shares
-   Promoter holding before IPO
-   Promoter holding after IPO
-   Public shareholding
-   Basic EPS
-   Diluted EPS
-   Post-IPO net worth

Calculate post-IPO shares using fresh issue shares added to pre-IPO
outstanding shares. OFS transfers existing shares and must not be added
to total outstanding shares.

Validate post-IPO EPS using the appropriate earnings basis and
post-issue diluted share count. Clearly disclose the period and EPS
basis. Do not assume that PAT divided by an arbitrary share count is an
official EPS figure.

## Section E --- Company and business quality

Collect:

-   Business model
-   Products and services
-   Main revenue sources
-   Customer concentration
-   Supplier concentration
-   Export percentage
-   Geographic distribution
-   Promoter experience and background
-   Management experience
-   Competitive advantages
-   Industry growth and market opportunity
-   Regulatory risks
-   Litigation information
-   Related-party transactions
-   Key business risks

Allow Admin and Analyst notes, each with author and timestamp.

## Section F --- Peer and competitor analysis

Allow multiple peer companies. For each peer collect:

-   Company name
-   Industry and business description
-   Current market price
-   Market capitalisation
-   EPS and EPS period
-   P/E
-   EV/EBITDA
-   P/B
-   Revenue
-   PAT
-   ROE
-   ROCE
-   Debt-to-equity
-   Financial reporting period
-   Source
-   Last updated timestamp

Assess business-model comparability, product mix, margins, scale and
geography. Do not select peers only because their names or broad sectors
look similar.

## Section G --- Market conditions

Collect or retrieve, subject to provider availability:

-   Nifty 50 performance
-   Sensex performance
-   Relevant sector index performance
-   India VIX
-   Market trend and volatility
-   Recent IPO performance
-   Sector sentiment
-   Comparable IPO listing returns

Every market observation must have an as-of timestamp and source.

## Section H --- Anchor and subscription information

Fields:

-   Anchor allocation date
-   Total anchor allocation
-   Institutional investor details, where available
-   QIB shares offered and bid
-   NII shares offered and bid
-   Retail shares offered and bid
-   Employee shares offered and bid
-   Shareholder shares offered and bid
-   Overall subscription

Keep fields unavailable until reliable data is published. Never display
missing data as zero.

## Section I --- GMP observation entry

Allow manual entry of an actual reported GMP observation, subject to the
platform's compliance configuration.

Fields:

-   IPO
-   Reported GMP amount
-   Observation date and time
-   Source name
-   Source URL
-   Source category
-   Verification status
-   Reliability classification
-   Notes
-   Entered by
-   Entry timestamp

Store each observation as a separate historical record. Never overwrite
previous observations. A reported quote is not proof of an executed
trade.

## Section J --- Documents and sources

Support:

-   DRHP
-   RHP
-   Prospectus
-   Annual reports
-   Financial statements
-   Credit rating reports
-   Official exchange documents
-   Other research documents

Store document name, type, file or URL, upload timestamp, reporting
period, page reference, extraction status and verification status.

## Section K --- Approval and analysis controls

Provide:

-   Save Draft
-   Validate Information
-   Approve Data
-   Generate Initial IPO Analysis
-   Generate Updated Prediction

Show:

-   Missing mandatory fields
-   Financial validation errors
-   Price-band validation
-   Issue-size reconciliation
-   EPS validation
-   Source completeness
-   Peer-data completeness
-   Data quality score
-   Fields awaiting human verification

Only enable a particular analysis when its required inputs are present
and valid. Partial analysis should remain possible, with unavailable
sections clearly labelled.

# 6. Financial Calculation Engine

All authoritative financial calculations must run in backend Python
services, not be independently reimplemented in Vue.

Implement and test:

## IPO P/E

IPO P/E = issue price / post-IPO diluted EPS.

Show the price point, EPS basis, financial period and whether EPS is
reported or calculated. Do not calculate a meaningful P/E from zero or
negative EPS; show an appropriate unavailable or not meaningful state.

## Revenue CAGR

CAGR = ((final revenue / initial revenue) \^ (1 / number of years) - 1)
× 100.

## PAT CAGR

Use only when the starting and ending PAT values make CAGR
mathematically meaningful. Explain cases involving negative or zero PAT.

## PAT margin

PAT margin = PAT / revenue × 100.

## EBITDA margin

EBITDA margin = EBITDA / revenue × 100.

## ROE

ROE = PAT / average shareholders' equity × 100.

## ROCE

ROCE = EBIT / average capital employed × 100.

## Debt-to-equity

Debt-to-equity = total debt / shareholders' equity.

## Enterprise value

EV = market capitalisation + debt - cash and cash equivalents, with
consistent date and definition.

## EV/EBITDA

EV/EBITDA = enterprise value / EBITDA.

Handle negative, zero, missing and inconsistent denominators explicitly.
Preserve formula version and inputs for reproducibility.

# 7. Valuation Engine

Implement multiple approaches and show assumptions.

## A. Peer P/E valuation

Fair value per share = normalised EPS × justified peer P/E.

## B. DCF valuation

Include:

-   Revenue forecasts
-   EBITDA margin assumptions
-   Tax
-   Working capital
-   Capital expenditure
-   Free cash flow
-   Discount rate
-   Terminal growth
-   Terminal value
-   Enterprise-to-equity bridge
-   Fully diluted share count

## C. EV/EBITDA valuation

## D. P/B valuation

## E. Scenario valuation

Generate conservative, base and optimistic cases.

Do not blindly apply one valuation multiple. Explain peer selection,
adjustments, assumptions, limitations and sensitivity. Avoid false
precision.

# 8. Fundamental Quality Score

Create an explainable score out of 100.

Initial configurable weights:

  Parameter                     Weight
  --------------------------- --------
  Revenue growth                   15%
  Profit growth                    15%
  Profitability                    15%
  Debt and liquidity               10%
  Cash-flow quality                15%
  ROE and ROCE                     10%
  Industry outlook                 10%
  Management and governance        10%

Score each component and normalise the final score to 100.

Display:

-   Overall score
-   Component scores
-   Positive factors
-   Risk deductions
-   Missing data
-   Scoring explanation
-   Data quality
-   Score methodology version

These are initial heuristic weights, not proven predictors. Make them
configurable and calibrate them against historical data before claiming
predictive validity.

# 9. Pre-Subscription GMP and Listing Assessment

Build a core pre-subscription engine that can work without actual GMP.

Keep these three concepts separate at all times:

1.  Fundamental valuation upside.
2.  Model-estimated listing return or listing-price range.
3.  Actual observed GMP.

Never label a model-generated listing estimate as actual GMP. Do not
manufacture an unofficial market quote.

## Pre-subscription inputs

Use available verified information:

-   IPO P/E and peer P/E
-   Fair valuation
-   Financial quality score
-   Revenue and PAT growth
-   ROE and ROCE
-   Debt and cash flow
-   Issue size and issue structure
-   Fresh issue and OFS proportions
-   Sector and broader market conditions
-   Comparable IPO listing performance
-   Management and business risks

## Prediction methods

### Model A --- Fundamental valuation

Estimate a valuation range using financials and peer valuation.

### Model B --- Historical comparable IPOs

Identify comparable IPOs using documented similarity criteria and
analyse their historical listing returns.

### Model C --- Market conditions

Evaluate sector performance, market direction and volatility.

### Model D --- Statistical or ML model

Use only after sufficient high-quality historical data is available and
the model passes out-of-sample validation.

## Initial output

Generate:

-   Bearish scenario
-   Base scenario
-   Bullish scenario
-   Estimated listing-price range
-   Estimated listing-return range
-   Positive-return probability only if calibrated and validated
-   Prediction interval where statistically justified
-   Confidence
-   Data quality score
-   Key positive factors
-   Key negative factors
-   Missing information

When actual GMP is unavailable, show:

**Actual GMP: Not Available**

**Pre-subscription theoretical listing assessment: Available**, if its
required inputs are sufficient.

A model may estimate a listing outcome, but must not claim to know the
actual grey-market quote.

# 10. Actual GMP Tracker

Implement a separate GMP module, subject to the legal and contractual
publication controls in this specification.

Store multiple timestamped observations.

## Calculations

-   GMP percentage = reported GMP / relevant issue price × 100.
-   GMP-implied listing price = relevant issue price + reported GMP.

Label this as a quote-derived implied price, not a guaranteed listing
price.

Calculate:

-   Latest observation per source
-   Latest eligible observation
-   Median and mean
-   Minimum and maximum
-   Time-weighted statistic, where methodology is documented
-   Historical movement
-   Change from previous observation
-   Quote freshness
-   Source reliability
-   Source agreement or disagreement

Show historical line charts with source filters.

Flag stale, unverified, conflicting, suspicious or outlier observations.
Do not silently combine conflicting sources into a single authoritative
value.

# 11. Subscription Analysis

Track applicable categories:

-   QIB
-   NII
-   Retail
-   Employee
-   Shareholder
-   Overall

Subscription multiple = shares bid / shares offered.

Calculate subscription momentum only when observations have comparable
timestamps and category definitions.

Generate revised analysis when new verified subscription data arrives.
Do not display unavailable values as zero.

# 12. Listing Prediction Engine

Use eligible inputs from:

-   Fundamental valuation
-   Comparable IPO history
-   Market conditions
-   Subscription demand
-   Anchor allocation
-   GMP observations, where permitted and appropriate

Generate:

-   Bearish listing price
-   Base listing price
-   Bullish listing price
-   Expected return percentage
-   Prediction interval
-   Positive-return probability, only if calibrated
-   Confidence
-   Data quality
-   Key drivers

Use configurable, historically validated model weights. Record the exact
input snapshot, model version and timestamp for every prediction.

# 13. Machine Learning and Backtesting

Candidate models:

-   Linear Regression
-   Ridge Regression
-   Random Forest
-   XGBoost
-   Quantile Regression
-   Logistic Regression

Do not train or publish models without sufficient, relevant,
high-quality historical observations.

Use chronological train, validation and test sets. Prevent leakage by
ensuring that each historical prediction uses only information available
at its prediction timestamp.

Evaluate:

-   MAE
-   RMSE
-   R² where appropriate
-   Directional accuracy
-   Precision and recall
-   Brier score
-   Prediction interval coverage
-   Calibration
-   Performance by IPO segment and market regime

Maintain model versions, training-data snapshots, feature definitions,
validation reports and deployment approvals. Monitor drift and allow
rollback.

# 14. Live Data Tracking and Automation Engine

Build a robust automated data collection and update system using Celery
Beat, Redis and Celery workers.

## A. Source connector architecture

Create independent connectors for:

1.  Official IPO announcements and filings.
2.  Subscription data.
3.  Company financial information.
4.  Market indices and volatility.
5.  Listed peer market data.
6.  Permitted GMP data providers.
7.  Official listing results.

Each connector must support:

-   Independent configuration
-   Secure credentials
-   Configurable refresh frequency
-   Timeout handling
-   Retry mechanism
-   Rate-limit handling
-   Source availability status
-   Last successful fetch
-   Last failed fetch
-   Data freshness
-   Connector-specific error logs

Prefer official APIs, licensed feeds and authorised data providers. Do
not assume a publicly viewable website grants permission to scrape or
redistribute its data. Do not bypass access controls, CAPTCHAs,
authentication or contractual restrictions.

## B. Suggested scheduler configuration

Use Asia/Kolkata timezone.

Suggested starting schedules, subject to provider limits, data
availability and licensing:

  -----------------------------------------------------------------------
  Data type                           Suggested schedule
  ----------------------------------- -----------------------------------
  IPO calendar and official changes   Every 1--6 hours

  Subscription during active bidding  Every 1--5 minutes, if provider
                                      permits

  Permitted GMP source                Every 15--30 minutes, if permitted

  Market data                         Provider-defined frequency

  Financial document discovery        Daily

  Listing result checks               Around official listing date
  -----------------------------------------------------------------------

These are configurable polling targets, not guarantees of real-time
coverage.

Allow Admin to pause, resume, change intervals and manually trigger a
job. Apply per-provider rate limits.

## C. GMP observation ingestion

For each incoming observation store:

-   IPO ID
-   Source ID
-   Reported GMP
-   Observation timestamp supplied by source
-   Collection timestamp
-   Source URL
-   Source category
-   Verification status
-   Reliability classification
-   Raw response or immutable response reference
-   Processing status

Detect duplicates using source, IPO, value and observation timestamp,
with a provider-specific identity where available.

Flag conflicting observations. Preserve all source-level observations.

Never overwrite older observations. Never convert missing observations
into zero. Never mark cached information as fresh.

## D. Automatic change detection

Whenever new data arrives:

1.  Validate source and response.
2.  Check observation timestamp and freshness.
3.  Compare against previous observations.
4.  Detect duplicate, conflicting or unusual values.
5.  Apply validation and approval rules.
6.  Store the new observation.
7.  Trigger relevant calculations.
8.  Create an audit event.
9.  Send configured notifications.

Allow configurable alerts such as:

-   GMP change greater than a configured rupee threshold.
-   GMP percentage change greater than a configured threshold.
-   Conflicting source values.
-   Stale source.
-   Source API unavailable.
-   Official IPO dates or price band changed.
-   Subscription demand changed materially.
-   A prediction has been recalculated.

Thresholds must be configurable per IPO or globally. Do not imply that
an alert threshold is a trading signal.

## E. Automatic prediction recalculation

Trigger a new prediction run when relevant validated inputs change,
including:

-   Financial data
-   Issue price or issue structure
-   Capital structure
-   Peer valuation
-   Subscription figures
-   Anchor allocation
-   Eligible GMP observations
-   Market conditions

Use idempotent jobs and avoid duplicate prediction runs for the same
input version and trigger.

Every prediction stores:

-   Prediction ID
-   IPO ID
-   Generation timestamp
-   Trigger event
-   Full input snapshot or immutable snapshot reference
-   Data-source references
-   Model version
-   Methodology version
-   Scenario values
-   Confidence and data quality
-   Warnings and limitations

Do not update old prediction records.

## F. Live dashboard updates

Use WebSockets to push validated updates to connected clients.

When new information is processed:

-   Update relevant IPO cards.
-   Update charts.
-   Update last-updated timestamps.
-   Show changed fields.
-   Show source and verification status.
-   Display notification.
-   Preserve historical records.

Provide polling fallback if WebSockets are unavailable. Use reconnect
logic and avoid excessive polling.

## G. Automation Control Centre

Create an Admin page named **Automation Control Centre**.

Display:

-   Active connectors
-   Connector status
-   Last successful update
-   Last failed update
-   Next scheduled update
-   Job queue and job status
-   Failed jobs
-   Retry count
-   API response time
-   New observations
-   Rejected observations
-   Pending human verification
-   Stale data warnings
-   Recent change events

Admin actions:

-   Enable or disable a connector
-   Change refresh interval
-   Run a job manually
-   Pause or resume automation
-   Retry a failed job
-   Review rejected observations
-   Approve or reject observations where review is required
-   View connector logs
-   Test provider connectivity

## H. Failure management

Implement:

-   Exponential backoff
-   API timeouts
-   Circuit breakers
-   Provider rate limits
-   Duplicate detection
-   Outlier detection
-   Source reliability rules
-   Stale-data warnings
-   Job execution logs
-   Error monitoring
-   Manual-entry fallback

A failing provider must not stop the entire pipeline. Preserve the last
known value but visibly mark its timestamp and stale status.

# 15. Regulatory and Publication Controls

Treat GMP collection, processing, storage, display and redistribution as
separate capabilities.

Before enabling any of them, require a documented compliance review of
applicable Indian law, SEBI requirements, exchange rules, provider
licences and contractual restrictions.

The platform must not assume that public availability means unrestricted
redistribution.

Implement independent feature controls for:

-   GMP collection
-   GMP storage
-   Internal GMP analysis
-   GMP display
-   GMP notifications
-   GMP-based prediction inputs
-   Public report distribution

Restrict public display or dissemination where required. Maintain source
attribution and audit history. Provide an Admin-controlled compliance
mode that can disable affected functionality without disabling the rest
of IPO analysis.

Do not present the platform as SEBI-approved or as providing regulated
investment advice unless the necessary authorisation genuinely exists.

# 16. Dashboard and IPO Research Page

Every IPO must have a detailed research dashboard.

## Company overview

-   Company details
-   Sector
-   Business overview
-   Issue information

## Financial overview

-   Revenue chart
-   PAT chart
-   EPS
-   Profitability
-   Debt
-   Cash flow

## Valuation overview

-   IPO P/E
-   Peer P/E
-   Fair value
-   Premium or discount
-   DCF assumptions and sensitivity

## Fundamental analysis

-   Quality score
-   Strengths
-   Weaknesses
-   Risks
-   Missing data

## GMP overview

-   Availability status
-   Latest eligible observation
-   Observation timestamp
-   Source
-   Historical chart
-   Verification and freshness

## Listing prediction

-   Bearish scenario
-   Base scenario
-   Bullish scenario
-   Expected return
-   Confidence
-   Data quality
-   Model version

## Subscription analysis

-   QIB
-   NII
-   Retail
-   Overall demand

## Prediction history

Show changes across:

-   Pre-subscription
-   During subscription
-   Post-subscription
-   Pre-listing
-   Actual listing outcome

# 17. Database Architecture

Use PostgreSQL and SQLAlchemy models with migrations.

Create tables or equivalent well-normalised entities for:

-   users
-   roles
-   companies
-   ipos
-   ipo_price_bands
-   ipo_issue_details
-   financial_statements
-   financial_metrics
-   capital_structure
-   peer_companies
-   peer_valuations
-   company_profiles
-   ipo_documents
-   data_sources
-   data_observations
-   anchor_allocations
-   subscription_data
-   gmp_observations
-   fundamental_scores
-   valuation_results
-   prediction_runs
-   prediction_scenarios
-   model_versions
-   model_training_runs
-   listing_results
-   backtest_results
-   automation_connectors
-   automation_jobs
-   automation_events
-   notifications
-   audit_logs
-   job_logs
-   watchlists

Requirements:

-   Foreign keys
-   Unique and check constraints
-   Useful database indexes
-   Created and updated timestamps
-   Source traceability
-   Historical data retention
-   Immutable prediction snapshots
-   Consistent units and currencies
-   Soft deletion where appropriate
-   Explicit null handling

Use NUMERIC/DECIMAL for financial amounts where precision matters. Use
migrations; never require manual database creation.

# 18. Semi-Automatic Data Collection

Support three modes.

## Mode 1 --- Manual

Admin enters information and attaches source references.

## Mode 2 --- Semi-automatic

Admin uploads official documents. The system extracts candidate values
for review.

## Mode 3 --- Automatic

Fetch information from permitted official APIs and licensed data
providers.

Prioritise:

-   SEBI disclosures
-   NSE
-   BSE
-   Company investor-relations websites
-   Official prospectuses and annual reports
-   Licensed financial-data providers

Extracted PDF values must remain unverified until reviewed. Preserve
original text, page, reporting period, basis, unit, source document and
reviewer decision.

# 19. Roles and Permissions

## Admin

-   Full system access
-   Add and edit IPOs
-   Approve data
-   Manage users
-   Configure connectors
-   Manage model versions
-   Review sources
-   Generate predictions
-   View audit logs

## Analyst

-   Enter financial information
-   Upload documents
-   Verify extracted data
-   Add peer companies
-   Review financial analysis

## Researcher

-   Analyse IPOs
-   Generate research reports
-   View predictions
-   Conduct comparisons

## Viewer

-   View approved information
-   View reports and permitted predictions

Enforce role-based access control in the backend, not only by hiding
frontend controls.

# 20. Security and Audit Logging

Implement:

-   Argon2id password hashing
-   Secure authentication and session management
-   Role-based access control
-   CSRF protection
-   XSS protection
-   SQL injection protection
-   Rate limiting
-   Secure file upload validation
-   Strict CORS
-   Input validation
-   Database least privilege
-   Environment-based secrets
-   Secure backups

Audit events must record:

-   Actor
-   Action
-   Entity and record ID
-   Timestamp
-   Changed fields
-   Previous and new values where appropriate
-   Reason or note
-   Request/correlation ID

Track edits to financial figures, issue price, GMP observations,
approvals, model settings, prediction runs and connector settings.

Use append-only audit history for critical events. Never log passwords,
access tokens or secrets.

# 21. Notifications

Support in-app notifications and optional email or webhook delivery
where configured.

Notify relevant users about:

-   Significant validated data changes
-   Conflicting source values
-   Stale data
-   Failed collection jobs
-   New official filings
-   Prediction recalculation
-   Upcoming IPO dates
-   Listing result availability
-   Connector outages

Allow users to configure notification preferences. Avoid duplicate
notifications for repeated identical events.

# 22. Research Report Generation

Generate professional PDF research reports containing:

1.  Executive summary
2.  IPO details
3.  Company overview
4.  Financial analysis
5.  Valuation analysis
6.  Peer comparison
7.  Fundamental score
8.  Listing scenarios
9.  GMP observations, if permitted
10. Subscription information
11. Risk assessment
12. Methodology and assumptions
13. Data sources
14. Prediction timestamp
15. Model version
16. Limitations and disclosures

Distinguish verified facts, unverified inputs, model estimates and
third-party observations.

# 23. Testing Requirements

Create unit tests for every financial formula and validation rule.

Create integration tests for:

-   IPO creation and draft saving
-   Financial data entry
-   Data approval
-   Document extraction
-   Valuation generation
-   Listing prediction
-   GMP observation entry
-   Subscription updates
-   Connector polling
-   Duplicate detection
-   Conflicting source handling
-   Failed-job retry
-   Prediction versioning
-   WebSocket updates
-   Notification delivery
-   Report generation
-   Role permissions
-   Audit logging

Test edge cases:

-   Negative PAT
-   Negative or zero EPS
-   Zero revenue
-   Missing financial years
-   Missing peer data
-   Incomplete issue information
-   Missing GMP
-   Conflicting GMP observations
-   Stale observations
-   Invalid source URLs
-   Duplicate IPO records
-   Incorrect units
-   Issue-size reconciliation failure
-   Provider downtime
-   Rate limiting
-   Partial provider response
-   Worker restart
-   Duplicate job execution

Never silently produce misleading calculations.

# 24. Development Milestones

Implement one milestone at a time.

  Milestone   Scope
  ----------- --------------------------------------------------------------
  M0          Repository inspection, architecture and project foundation
  M1          Vue frontend and Flask backend
  M2          PostgreSQL, migrations and authentication
  M3          Complete Admin IPO Data Entry System
  M4          Document extraction and verification
  M5          Financial analysis engine
  M6          Valuation engine and peer comparison
  M7          Fundamental scoring and pre-subscription prediction
  M8          GMP tracker and subscription analysis, subject to compliance
  M9          Live connectors, Celery automation and dashboard updates
  M10         ML prediction, model monitoring and historical backtesting
  M11         Reports, security testing, deployment and documentation

Complete and test each milestone before starting the next. Do not
implement every milestone in one unverified code dump.

# 25. Project Structure

Use a modular structure similar to:

``` text
ipo-intelligence/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── api/
│   │   ├── services/
│   │   │   ├── financial_analysis.py
│   │   │   ├── valuation_engine.py
│   │   │   ├── listing_engine.py
│   │   │   ├── gmp_service.py
│   │   │   ├── data_validation.py
│   │   │   └── prediction_service.py
│   │   ├── connectors/
│   │   ├── tasks/
│   │   ├── security/
│   │   ├── audit/
│   │   └── config/
│   ├── migrations/
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── views/
│   │   ├── stores/
│   │   ├── services/
│   │   ├── router/
│   │   └── types/
│   └── package.json
├── docs/
│   ├── architecture.md
│   ├── api.md
│   ├── data-dictionary.md
│   ├── methodology.md
│   └── deployment.md
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

Adapt this to the existing repository rather than blindly replacing it.

# 26. Final Acceptance Criteria

The platform is complete only when an Admin can:

1.  Register and log in securely.
2.  Create an IPO record.
3.  Enter complete or partial information.
4.  Save a draft.
5.  Upload DRHP, RHP and other documents.
6.  Extract and verify financial information.
7.  Enter multiple years of financial statements.
8.  Enter peer companies.
9.  Enter issue structure and capital structure.
10. Validate and approve data.
11. Generate an initial analysis before subscription opens.
12. Calculate P/E, CAGR, ROE, ROCE and other ratios.
13. Generate peer-based valuation.
14. Generate an explainable fundamental score.
15. Generate bearish, base and bullish listing scenarios.
16. See actual GMP as unavailable when no valid observation exists.
17. Enter permitted actual GMP observations.
18. Track source-level GMP changes and history.
19. Update subscription information.
20. Configure and monitor automated connectors.
21. Run, pause, resume and retry collection jobs.
22. Receive validated live dashboard updates.
23. Generate revised prediction snapshots.
24. Compare predictions against actual listing outcomes.
25. Run historical backtests.
26. Generate listing-gain and long-term 'Should I Apply?' assessments.
27. Review assessment reasoning, risks, data freshness and confidence.
28. Calculate application amount from lot size and price band.
29. Generate PDF research reports.
30. Inspect complete audit and automation logs.

# 27. Strict Engineering Rules

-   Inspect the existing repository before coding.
-   Preserve working modules unless a change is justified.
-   Build modular, maintainable code.
-   Keep financial calculations in backend services.
-   Never fabricate market data, GMP, subscription data or sources.
-   Never hardcode credentials.
-   Never treat unverified extracted values as approved.
-   Never confuse actual GMP with model estimates.
-   Never use future data in historical predictions.
-   Never claim model accuracy without out-of-sample testing.
-   Implement database migrations.
-   Write tests for critical features.
-   Document APIs and data sources.
-   Respect provider terms, rate limits and applicable regulations.
-   Display timestamps and freshness for changing data.
-   Keep old observations and prediction snapshots.
-   Report limitations honestly.
-   Provide manual fallback when external data is unavailable.

For every milestone, report:

1.  Implemented functionality
2.  Files created
3.  Files modified
4.  Database changes
5.  API endpoints
6.  Tests executed
7.  Test results
8.  Known issues
9.  Remaining work
10. Local run instructions


# 13A. "SHOULD I APPLY?" IPO DECISION-SUPPORT ENGINE

Build a dedicated **Should I Apply?** module that helps users evaluate whether an IPO may be suitable for further consideration. It must not present a guaranteed outcome or replace the user's own judgement.

Support two separate objectives:
- Listing-gain applicant.
- Long-term investor.

## A. Optional user decision profile

Allow the user to optionally provide:
- Investor category: Retail, NII, QIB or other supported category.
- Objective: Listing gain, long-term investment, or undecided.
- Intended investment amount.
- Maximum amount they are comfortable risking.
- Risk tolerance: Low, medium or high.
- Intended holding period.
- Whether they can tolerate a listing loss.
- Existing exposure to the company or sector, if voluntarily provided.

Do not collect unnecessary personal information. Never request broker passwords, UPI PINs, OTPs or bank passwords.

## B. Evaluation inputs

Use the latest eligible, timestamped information:
- Fundamental quality score.
- Company financial performance and consistency.
- IPO valuation versus suitable peers.
- DCF and other valuation outputs, with assumptions.
- Business model and industry outlook.
- Promoter and management assessment.
- Debt, cash flow and governance risks.
- Fresh issue versus OFS structure.
- Issue size and dilution.
- Anchor allocation, when officially available.
- Subscription demand, when officially available.
- Market conditions and volatility.
- Historical comparable IPO outcomes.
- Actual GMP observations only where collection and use are legally and contractually permitted.

GMP is an unofficial and potentially unreliable sentiment indicator, not proof of likely listing performance. If GMP is unavailable, do not invent or substitute a model-generated number.

## C. Separate decision tracks

### Listing-gain assessment

Evaluate valuation relative to peers, comparable IPO listing performance, market trend and volatility, subscription demand when available, eligible GMP observations if permitted, issue size and supply/demand factors, and potential downside if the IPO lists below its issue price.

### Long-term investment assessment

Evaluate business quality, competitive position, revenue and profit growth, cash-flow quality, ROE and ROCE, debt, management and governance, industry outlook, valuation relative to fundamentals, use of IPO proceeds and long-term financial sustainability.

Do not use short-term GMP as a substitute for long-term fundamental analysis.

## D. Decision output

Display one of these evidence-based outcomes:

- **Potentially attractive** — available evidence is comparatively supportive, subject to stated risks.
- **Consider carefully** — evidence is mixed or important uncertainties remain.
- **High risk / weak case** — risks or valuation concerns materially outweigh available positives.
- **Insufficient information** — not enough verified information to produce a responsible assessment.

Use the user-facing question **"Should I consider applying?"** Explain that the output is decision support, not a guaranteed instruction to apply or avoid.

Do not show a confident outcome when critical information is missing. Display missing inputs and explain their impact.

## E. Explainable scoring

Create configurable scores out of 100, with separate assessments for:
- Fundamental quality.
- Valuation attractiveness.
- Business and governance risk.
- Market conditions.
- Demand and subscription evidence.
- Listing-gain indicators.
- Long-term investment suitability.

Do not blindly combine every category into one score. Show separate listing-gain and long-term assessments.

Initial weights are experimental. Document, backtest and calibrate them before describing them as predictive. Avoid double-counting correlated indicators such as GMP and subscription sentiment.

For every assessment show positive factors, negative factors, major risks, missing or unverified information, data freshness, sources, methodology and model version, confidence and limitations, and bearish/base/bullish outcomes.

## F. Application affordability and practical checklist

Calculate the estimated application amount using the applicable category, lot size and issue price.

Show:
- Minimum application amount.
- Number of lots selected.
- Total application amount.
- Relevant category eligibility notes.
- IPO opening and closing dates.
- Application deadline reminder.
- Funds availability reminder.
- Official application channels and links, when verified.

Do not assume allotment. Explain that an application does not guarantee shares.

Do not collect or store UPI PINs, OTPs, broker credentials or bank passwords. Do not submit an IPO application or initiate payment unless a separately authorised and compliant integration is deliberately built and the user explicitly confirms the action.

## G. Recommendation safeguards

- Never guarantee listing gains or returns.
- Never call an IPO risk-free.
- Never fabricate financial data, subscription figures or GMP.
- Never treat high GMP as sufficient reason to apply.
- Never treat oversubscription as proof of future returns.
- Distinguish facts, estimates and opinions.
- Show timestamps and sources for material inputs.
- If the IPO is too risky or information is insufficient, say so clearly.
- Allow users to inspect the reasoning behind every conclusion.
- Display: "This tool provides research and decision support, not personalised investment advice. IPOs can result in partial or total loss of invested capital."

## H. Decision history and comparison

Save each assessment as a timestamped snapshot containing:
- IPO ID.
- User-selected objective and relevant profile inputs.
- Data snapshot.
- Assessment result and component scores.
- Explanation.
- Model and methodology version.
- Generation timestamp.

When IPO information changes, create a new assessment and show what changed. Do not silently overwrite previous assessments.

Allow comparisons at IPO announcement, before subscription, during subscription, IPO closing and before listing.

## I. Acceptance tests

The module is complete only when:
1. A user can select listing-gain or long-term objective.
2. The system evaluates the appropriate factors for that objective.
3. The system can return "Insufficient information".
4. Missing and stale data are visibly identified.
5. GMP is not fabricated or treated as guaranteed.
6. The result explains positives and risks.
7. Application amount is correctly calculated from lot size and price information.
8. Previous assessments remain available.
9. The user can compare changed assessments.
10. No broker, UPI or bank authentication secrets are requested or stored.


# 28. Final Command

Build **IPO INTELLIGENCE** as a professional Indian IPO financial
research, valuation, live data automation and listing prediction
platform.

Its key differentiator must be the ability to analyse an IPO before
subscription opens using available, verified information, then
automatically incorporate new permitted data as it becomes available.

The Admin must be able to enter the available IPO information and select
**Generate Initial IPO Analysis** to receive:

-   Financial quality analysis
-   IPO valuation
-   Peer comparison
-   Fundamental score
-   Market assessment
-   Theoretical listing-price scenarios
-   Prediction confidence
-   Data quality assessment
-   Actual GMP availability status

As new information arrives, the system must detect changes, validate the
source, preserve the observation, recalculate eligible analysis and
update the dashboard without deleting earlier predictions.

**START WITH MILESTONE 0. INSPECT THE EXISTING REPOSITORY FIRST. DO NOT
IMPLEMENT ALL MILESTONES IN A SINGLE STEP.**
