"""Small local persistence layer for saved business profiles and sessions."""

from __future__ import annotations

import json
import hashlib
from pathlib import Path
from typing import Any
from datetime import datetime, timezone

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
PROFILE_FILE = DATA_DIR / "profiles.json"
HISTORY_FILE = DATA_DIR / "history.json"


def save_profile(profile: dict[str, Any]) -> None:
    email = str(profile.get("email", "")).strip().casefold()
    if not email:
        return
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    profiles = load_profiles()
    profiles[email] = profile
    PROFILE_FILE.write_text(json.dumps(profiles, indent=2), encoding="utf-8")


def load_profiles() -> dict[str, dict[str, Any]]:
    if not PROFILE_FILE.exists():
        return {}
    try:
        value = json.loads(PROFILE_FILE.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}


def _account_id(email: str) -> str:
    return hashlib.sha256(email.strip().casefold().encode("utf-8")).hexdigest()


def load_history(email: str, journey: str | None = None) -> list[dict[str, Any]]:
    """Return saved sessions for this profile, optionally limited to one journey."""
    if not email.strip() or not HISTORY_FILE.exists():
        return []
    try:
        data = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
        entries = data.get(_account_id(email), []) if isinstance(data, dict) else []
        if not isinstance(entries, list):
            return []
        if journey:
            entries = [entry for entry in entries if entry.get("journey") == journey]
        return sorted(entries, key=lambda entry: entry.get("created_at", ""), reverse=True)
    except (json.JSONDecodeError, OSError, AttributeError):
        return []


def get_history_entry(email: str, entry_id: str) -> dict[str, Any] | None:
    return next((entry for entry in load_history(email) if entry.get("id") == entry_id), None)


def save_history_entry(email: str, journey: str, title: str, request: str, profile: dict[str, Any], result: Any) -> str:
    """Persist a completed journey under the account email and return its ID."""
    if not email.strip():
        raise ValueError("An email is required to save history.")
    if journey not in {"startup", "discovery", "growth"}:
        raise ValueError("Unknown journey type.")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    try:
        data = json.loads(HISTORY_FILE.read_text(encoding="utf-8")) if HISTORY_FILE.exists() else {}
    except (json.JSONDecodeError, OSError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    account_id = _account_id(email)
    entries = data.get(account_id, [])
    if not isinstance(entries, list):
        entries = []
    outputs = getattr(result, "outputs", {})
    notices = getattr(result, "notices", [])
    result_data = {"route": getattr(result, "route", journey), "outputs": outputs, "notices": notices}
    entry_id = hashlib.sha256(f"{account_id}:{datetime.now(timezone.utc).isoformat()}:{len(entries)}".encode()).hexdigest()[:16]
    entries.append({
        "id": entry_id,
        "journey": journey,
        "title": title.strip()[:100] or "Business plan",
        "request": request,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "profile": profile,
        "result": result_data,
    })
    data[account_id] = entries
    HISTORY_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    return entry_id
