"""Adapters from the Streamlit coordinator to the untouched growth module."""

from __future__ import annotations

import io
import os
import sys
from pathlib import Path
from typing import Any

from dotenv import dotenv_values

PACKAGE_ROOT = Path(__file__).resolve().parent
if str(PACKAGE_ROOT) not in sys.path:
    sys.path.insert(0, str(PACKAGE_ROOT))

from agents.ai_agent import AIError, summarize
from agents.growth_agent import build_report
from utils.data_loader import DataError, load_data


def _report(context: dict[str, Any]) -> dict[str, Any]:
    """Build one cached report so the growth and inventory panels share data."""
    cached = context.get("_growth_module_report")
    if isinstance(cached, dict):
        return cached

    profile = context.get("profile", {})
    csv_data = profile.get("growth_csv_bytes") if isinstance(profile, dict) else None
    if not csv_data:
        raise DataError("Upload a sales and inventory CSV file to run the growth agents.")

    try:
        df = load_data(io.BytesIO(csv_data))
    except DataError:
        raise
    except (TypeError, ValueError) as exc:
        raise DataError(f"Could not read the uploaded CSV: {exc}") from exc

    settings = {**dotenv_values(PACKAGE_ROOT.parent / ".env"), **os.environ}
    report = build_report(
        df,
        safety_days=int(settings.get("SAFETY_DAYS") or 7),
        cover_days=int(settings.get("COVER_DAYS") or 30),
    )
    api_key = (settings.get("GEMINI_API_KEY") or "").strip()
    if api_key:
        model = settings.get("GEMINI_MODEL") or "gemini-3.1-flash-lite"
        try:
            report["ai_summary"] = summarize(report, api_key, model)
        except AIError as exc:
            report["ai_error"] = str(exc)
    context["_growth_module_report"] = report
    return report


def growth_agent(context: dict[str, Any]) -> dict[str, Any]:
    report = _report(context)
    output: dict[str, Any] = {"actions": report["actions"]}
    if report.get("ai_summary"):
        output["ai_summary"] = report["ai_summary"]
    if report.get("ai_error"):
        output["ai_summary_status"] = report["ai_error"]
    elif not report.get("ai_summary"):
        output["ai_summary_status"] = "Add GEMINI_API_KEY to .env to enable the growth module’s optional Gemini summary."
    return output


def sales_inventory_agent(context: dict[str, Any]) -> dict[str, Any]:
    report = _report(context)
    return {"sales": report["sales"], "inventory": report["inventory"]}
