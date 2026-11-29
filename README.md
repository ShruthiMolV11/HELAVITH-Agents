# Helavith — AI Business Guidance

Helavith is a business-focused assistant that routes startup and growth requests to specialist agents and presents their recommendations in a Streamlit dashboard.

## Team ownership

- **Member 1 — StartupMate:** `startupmate/` (idea discovery, validation, market research, financial planning, funding)
- **Member 2 — Vyapaar Growth:** `business_growth/` (growth and sales/inventory)
- **Member 3 — Platform integration:** `main_platform/` (dashboard, coordinator, persistence, agent adapters)

## Run locally

Use Python 3.10 or newer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run main_platform/app.py
```

Member 1's original Gemini agent files live in `startupmate/`. They are copied as-is; `main_platform/integration.py` adapts their existing function names and arguments to the dashboard. Discovery calls the opportunity agent; an idea-startup request routes through validation, market research, financial planning, and funding.

Member 2's growth module is integrated under `business_growth/`. Its original agents and data loader are copied unchanged; `business_growth/platform_adapter.py` adapts them to the coordinator. On the **I Already Have a Business** page, download the CSV template, fill it with one row per product per month, then upload it for sales, profit, inventory, reorder, and action analysis. Required columns are `date`, `product`, `units_sold`, `unit_price`, `unit_cost`, `stock`, and `lead_time_days`; dates use `YYYY-MM-DD`. Install the added Pandas dependency with `pip install -r requirements.txt`. The Gemini summary is optional; deterministic sales and inventory analysis works without a key.

## Gemini configuration

Copy `.env.example` to `.env` and set `GEMINI_API_KEY` before running the agents. Never commit `.env` or share the key. The agents use Google's `google-genai` Python SDK.

## Integration contract

The startup adapters call the team functions without modifying those agent files. Financial planning needs planned units, unit cost, selling price, and fixed expenses; the funding agent needs a funding amount. These optional inputs are in the startup form. If the Gemini key or SDK is unavailable, the coordinator shows starter guidance and an agent status notice. `main_platform/database.py` stores local profiles in `data/profiles.json`; this is suitable for a prototype, not multi-user production deployment.

The growth and startup reports are saved to local history by profile email. For a deployed multi-user app, replace local JSON persistence with a hosted database and real account authentication.
