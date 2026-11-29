"""Route a business request to the relevant specialist agents.

The coordinator is deliberately independent of Streamlit so it can be used from
the UI, a CLI, or a future LangGraph workflow.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable


Agent = Callable[[dict[str, Any]], Any]


@dataclass
class CoordinationResult:
    route: str
    outputs: dict[str, Any] = field(default_factory=dict)
    notices: list[str] = field(default_factory=list)


class Coordinator:
    """Select and run available agents for startup or growth requests."""

    STARTUP_AGENTS = ("opportunity", "validation", "market", "financial", "funding")
    GROWTH_AGENTS = ("growth", "sales_inventory")

    def __init__(self, agents: dict[str, Agent] | None = None) -> None:
        self.agents = agents or {}

    @staticmethod
    def classify(request: str, business_stage: str = "Not started") -> str:
        text = f"{request} {business_stage}".lower()
        growth_terms = ("existing", "grow", "growth", "revenue", "profit", "sales", "inventory", "expand")
        return "growth" if any(term in text for term in growth_terms) else "startup"

    def run(self, profile: dict[str, Any], request: str, route: str = "auto") -> CoordinationResult:
        selected_route = self.classify(request, str(profile.get("business_stage", ""))) if route == "auto" else route
        if selected_route not in {"startup", "growth"}:
            raise ValueError("route must be 'auto', 'startup', or 'growth'")

        result = CoordinationResult(route=selected_route)
        if selected_route == "startup" and profile.get("journey") == "discovery":
            selected = ("opportunity",)
        else:
            selected = self.STARTUP_AGENTS if selected_route == "startup" else self.GROWTH_AGENTS
        context = {"profile": profile, "request": request, "route": selected_route, "journey": profile.get("journey", selected_route)}
        for name in selected:
            agent = self.agents.get(name)
            if agent is None:
                result.notices.append(f"{name}: awaiting teammate implementation; showing a starter recommendation.")
                result.outputs[name] = starter_output(name, context)
                continue
            try:
                result.outputs[name] = agent(context)
            except Exception as exc:  # one agent failing should not hide the rest of the dashboard
                result.notices.append(f"{name} agent failed: {exc}")
                result.outputs[name] = starter_output(name, context)
        return result


def starter_output(agent_name: str, context: dict[str, Any]) -> str:
    """Useful deterministic output until the specialist modules are connected."""
    profile = context["profile"]
    sector = profile.get("sector") or "your chosen sector"
    budget = profile.get("budget") or "your available budget"
    templates = {
        "opportunity": f"Explore 3 low-cost opportunities in {sector}. Start with a service or small-batch offer that fits {budget}.",
        "validation": "Interview 10 likely customers, test a one-page offer, and seek 3 paid pre-orders before investing heavily.",
        "market": f"Map 5 local or online competitors in {sector}; compare their customer, price, promise, and distribution.",
        "financial": f"List one-time setup costs, monthly fixed costs, unit cost, and expected selling price. Keep a cash buffer within {budget}.",
        "funding": "Check current central and state government portals for eligibility before applying. Prepare identity, business plan, cost estimate, and bank documents; verify terms directly with the lender.",
        "growth": "Track weekly leads, conversion rate, average order value, gross margin, and repeat purchases. Improve the weakest metric first.",
        "sales_inventory": "Record each sale and stock movement. Set reorder points from average demand and supplier lead time; review slow-moving stock weekly.",
    }
    return templates.get(agent_name, "No starter recommendation is available yet.")
