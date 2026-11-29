"""Adapters that connect specialist modules to the platform coordinator.

The team-authored agent files are copied without edits. These adapters translate
the platform's context dictionary into each agent's existing function signature.
Imports stay lazy so a missing key or optional dependency cannot prevent the UI
from starting.
"""

from __future__ import annotations

import importlib.util
import os
from importlib import import_module
from pathlib import Path
from typing import Any, Callable

from dotenv import dotenv_values

from .coordinator import Agent, Coordinator

Context = dict[str, Any]
ArgumentBuilder = Callable[[Context], tuple[Any, ...]]
AgentSpec = tuple[str, str, ArgumentBuilder]


def _profile(context: Context) -> dict[str, Any]:
    value = context.get("profile", {})
    return value if isinstance(value, dict) else {}


def _idea(context: Context) -> str:
    return str(_profile(context).get("business_idea") or context.get("request", ""))


def _opportunity_args(context: Context) -> tuple[Any, ...]:
    profile = _profile(context)
    return (
        profile.get("budget", 0),
        profile.get("location", ""),
        profile.get("skills", ""),
        profile.get("interests") or profile.get("sector", ""),
    )


def _idea_budget_location(context: Context) -> tuple[Any, ...]:
    profile = _profile(context)
    return (_idea(context), profile.get("budget", 0), profile.get("location", ""))


def _market_args(context: Context) -> tuple[Any, ...]:
    profile = _profile(context)
    return (_idea(context), profile.get("location", ""), profile.get("budget", 0))


def _financial_args(context: Context) -> tuple[Any, ...]:
    profile = _profile(context)
    required = ("planned_units", "cost_per_unit", "selling_price", "fixed_expenses")
    missing = [field for field in required if profile.get(field) in (None, "")]
    if missing:
        raise ValueError("Add planned units, unit cost, selling price, and fixed expenses to run the financial agent.")
    if profile.get("budget", 0) <= 0 or profile["planned_units"] <= 0 or profile["selling_price"] <= 0:
        raise ValueError("Enter a positive starting budget, planned unit quantity, and selling price in the optional financial inputs.")
    return (
        _idea(context),
        profile.get("budget", 0),
        profile["planned_units"],
        profile["cost_per_unit"],
        profile["selling_price"],
        profile["fixed_expenses"],
    )


def _funding_args(context: Context) -> tuple[Any, ...]:
    profile = _profile(context)
    amount = profile.get("funding_amount", 0)
    if not amount:
        raise ValueError("Enter the funding amount you need to run the funding agent.")
    return (
        _idea(context),
        profile.get("sector", ""),
        amount,
        profile.get("location", ""),
        profile.get("business_stage", "Planning"),
    )


def _context_args(context: Context) -> tuple[Any, ...]:
    return (context,)


AGENT_SPECS: dict[str, AgentSpec] = {
    "opportunity": ("startupmate.opportunity_agent", "discover_opportunities", _opportunity_args),
    "validation": ("startupmate.idea_validation", "validate_business_idea", _idea_budget_location),
    "market": ("startupmate.market_research", "conduct_market_research", _market_args),
    "financial": ("startupmate.financial_agent", "calculate_financial_plan", _financial_args),
    "funding": ("startupmate.funding_agent", "find_funding_options", _funding_args),
    "growth": ("business_growth.platform_adapter", "growth_agent", _context_args),
    "sales_inventory": ("business_growth.platform_adapter", "sales_inventory_agent", _context_args),
}


def _lazy_agent(module_name: str, function_name: str, build_args: ArgumentBuilder) -> Agent:
    def run(context: Context) -> Any:
        module = import_module(module_name)
        function = getattr(module, function_name)
        if not callable(function):
            raise TypeError(f"{function_name} is not callable in {module_name}")
        output = function(*build_args(context))
        if output is None or (isinstance(output, str) and not output.strip()):
            raise RuntimeError("The agent returned no output.")
        return output

    return run


def load_agents() -> tuple[dict[str, Agent], list[str]]:
    agents: dict[str, Agent] = {}
    notices: list[str] = []
    for name, (module_name, function_name, build_args) in AGENT_SPECS.items():
        try:
            if importlib.util.find_spec(module_name) is None:
                notices.append(f"{name}: module not found ({module_name}).")
                continue
            agents[name] = _lazy_agent(module_name, function_name, build_args)
        except (ImportError, ModuleNotFoundError, ValueError) as exc:
            notices.append(f"{name}: unavailable ({exc}).")

    project_root = Path(__file__).resolve().parent.parent
    env_values = dotenv_values(project_root / ".env")
    if not (os.getenv("GEMINI_API_KEY") or env_values.get("GEMINI_API_KEY")):
        notices.append("Gemini API key missing: set GEMINI_API_KEY in the project .env file before running the AI agents.")
    return agents, notices


def build_coordinator() -> tuple[Coordinator, list[str]]:
    agents, notices = load_agents()
    return Coordinator(agents), notices
