"""Journey screens for the Helavith dashboard."""

from __future__ import annotations

import re
from typing import Any

import streamlit as st
from main_platform.database import get_history_entry, save_history_entry


def _hero(kicker: str, title: str, colored: str, subtitle: str, icon: str = "📈") -> None:
    st.html(f"<section class='hero'><div class='hero-kicker'>✦ &nbsp;{kicker}</div><h1>{title} <span>{colored}</span></h1><p>{subtitle}</p><div class='hero-art'>{icon}</div></section>")


def _number_default(profile: dict[str, Any], key: str) -> int | None:
    """Show zero as a placeholder so the first typed digit replaces it."""
    value = profile.get(key)
    return None if value in (None, "", 0, "0") else int(value)


def _run_plan(profile: dict[str, Any], coordinator: Any, request: str, route: str, journey: str) -> None:
    with st.spinner("Your business guide is preparing the next steps…"):
        result = coordinator.run(profile, request, route)
    st.session_state[f"last_result_{journey}"] = result
    st.session_state.active_history_id = None
    email = str(profile.get("email", "")).strip()
    if email:
        title = str(profile.get("business_idea") or profile.get("business_name") or request)
        if journey == "discovery":
            title = ", ".join(value for value in (profile.get("skills"), profile.get("interests")) if value) or "Business ideas"
        try:
            saved_profile = {key: value for key, value in profile.items() if key != "growth_csv_bytes"}
            st.session_state.active_history_id = save_history_entry(email, journey, title, request, saved_profile, result)
            st.success("Saved to your account history on this device.")
        except (OSError, ValueError) as exc:
            st.warning(f"Your guidance is ready, but it could not be saved: {exc}")
    else:
        st.info("Your guidance is ready. Add your email under Log in / Sign up to save it to your history.")


def _render_report_value(value: Any) -> None:
    """Render agent text and nested results consistently in a report section."""
    if isinstance(value, dict):
        for key, item in value.items():
            heading = str(key).replace("_", " ").strip().title()
            if key == "financial_data":
                st.markdown("**Calculated financial figures**")
                _render_report_value(item)
            elif isinstance(item, dict):
                st.markdown(f"**{heading}**")
                _render_report_value(item)
            else:
                currency_fields = {"available_budget", "production_cost", "fixed_expenses", "total_investment", "expected_revenue", "gross_profit", "net_profit", "remaining_budget", "contribution_per_unit", "funding_gap", "funding_amount", "budget", "cost_per_unit", "selling_price", "total_revenue", "total_profit", "revenue", "profit"}
                if key in currency_fields and isinstance(item, (int, float)):
                    display_value = f"₹{item:,.0f}" if float(item).is_integer() else f"₹{item:,.2f}"
                    st.markdown(f"**{heading}:** **{display_value}**")
                else:
                    st.markdown(f"**{heading}:**")
                    _render_report_value(item)
    elif isinstance(value, (list, tuple)):
        for index, item in enumerate(value, start=1):
            if isinstance(item, dict):
                title = next((str(item[key]) for key in ("name", "idea", "title", "scheme") if item.get(key)), f"Item {index}")
                with st.expander(f"{index}. {title}"):
                    _render_report_value(item)
            elif isinstance(item, (list, tuple)):
                _render_report_value(item)
            else:
                _render_report_value(item)
    elif value is not None:
        text = str(value)
        text = re.sub(r"₹\s*[\d,]+(?:\.\d+)?(?:\s*(?:–|-|to)\s*₹?\s*[\d,]+(?:\.\d+)?)?", lambda match: f"**{match.group(0)}**", text, flags=re.IGNORECASE)
        text = re.sub(r"(?im)^(\s*(?:[-*]\s*)?(?:important|recommendation|key takeaway|risk|next steps?|funding gap|estimated investment|total investment|eligibility)\s*:)", r"**\1**", text)
        st.markdown(text)


def _show_result(integration_notices: list[str], journey: str) -> None:
    email = str(st.session_state.get("profile", {}).get("email", "")).strip()
    active_id = st.session_state.get("active_history_id")
    entry = get_history_entry(email, active_id) if email and active_id else None
    if entry and entry.get("journey") == journey:
        result = entry.get("result", {})
        st.caption(f"Saved session · {entry.get('title', 'Business plan')} · {entry.get('created_at', '')[:10]}")
    else:
        result = st.session_state.get(f"last_result_{journey}")
    if not result:
        return
    st.markdown("### Your personalized guidance")
    st.caption("AI-generated recommendations based on your information")
    names = {"opportunity": "Business Opportunities", "validation": "Idea Validation", "market": "Market Research & Customers", "financial": "Financial Planning", "funding": "Funding Schemes", "growth": "Growth Strategy", "sales_inventory": "Sales & Inventory"}
    outputs = result.get("outputs", {}) if isinstance(result, dict) else result.outputs
    result_notices = result.get("notices", []) if isinstance(result, dict) else result.notices
    for index, (agent_name, output) in enumerate(outputs.items(), start=1):
        heading = names.get(agent_name, agent_name.replace("_", " ").title())
        with st.container(key=f"report_section_{journey}_{index}", border=True):
            with st.expander(f"{index}.  {heading}", expanded=index == 1):
                _render_report_value(output)
    notices = integration_notices + result_notices
    if notices:
        with st.expander("Agent connection status"):
            for notice in notices:
                st.caption(notice)
    st.caption("Funding and scheme details should be checked with the official portal or lender before applying.")


def render_home() -> None:
    _hero("AI-POWERED BUSINESS INTELLIGENCE & GUIDANCE", "Every great business", "starts with a Spark.", "Whether you have an idea, need inspiration, or want to grow your business — your next step starts here.", "🌱")
    st.html("<div class='section-kicker'>Choose your business journey</div>")
    journeys = [
        ("startup", "💡", "I Have a Business Idea", "Turn your idea into a practical business plan. Validate it, understand requirements, plan finances and explore funding.", "Explore my idea"),
        ("discovery", "🔎", "I Want to Discover an Idea", "Find opportunities that match your skills, interests, budget and location — starting with what you can afford.", "Find my business"),
        ("growth", "📊", "I Already Have a Business", "Understand performance, improve revenue and profit, and find your next growth opportunity.", "Grow my business"),
    ]
    cols = st.columns(3, gap="medium")
    for col, (page, icon, title, body, button) in zip(cols, journeys):
        with col:
            with st.container(key=f"journey_tile_{page}"):
                icon_col, content_col = st.columns([0.9, 3.1], vertical_alignment="center", gap="small")
                with icon_col:
                    st.html(f"<div class='journey-illustration' aria-hidden='true'>{icon}</div>")
                with content_col:
                    st.markdown(f"#### {title}")
                    st.html(f"<div class='journey-description'>{body}</div>")
                    open_journey = st.button(f"{button}  →", key=f"journey_{page}", type="primary")
                if open_journey:
                    st.session_state.page = page
                    st.rerun()
    st.html("<div class='feature-strip'><b>Your business journey. One intelligent platform.</b><br/><br/>✦ AI-powered guidance &nbsp;&nbsp; • &nbsp;&nbsp;⌖ Personalized roadmaps &nbsp;&nbsp; • &nbsp;&nbsp;♧ Funding insights &nbsp;&nbsp; • &nbsp;&nbsp;↗ Growth strategy</div>")


def render_startup(profile: dict[str, Any], coordinator: Any, integration_notices: list[str]) -> None:
    _hero("AI-POWERED STARTUP GUIDANCE", "Let’s turn your idea into", "a business.", "Tell us what you have in mind. We’ll help you validate it, understand your customers, plan the finances and discover the next steps.", "💡")
    left, right = st.columns([3.2, 1], gap="medium")
    with left:
        with st.container(key="startup_chat_card", border=True):
            st.html("<div class='agent-header'><div class='agent-avatar'>✦</div><div><b>VentureVista AI</b><br/><small>Your intelligent startup guide</small></div></div>")
            st.html("<div class='insight'>Hi! I’m VentureVista, your business guide. Share your idea or ask a question. We’ll work through the practical steps together.</div>")
            st.markdown("**You can ask:** `Is this idea viable?` · `How much investment will I need?` · `How do I find first customers?`")
            with st.form("startup_intake"):
                request = st.text_area("Tell us about your business idea", placeholder="Example: I want to sell homemade millet snacks in my city…", height=90)
                c1, c2 = st.columns(2)
                stage_options = ["Not started", "Idea stage", "Validating with customers", "Preparing to launch"]
                stage = c1.selectbox("Business stage", stage_options)
                sector = c2.text_input("Industry", value=profile.get("sector", ""), placeholder="Food, design, retail…")
                c3, c4, c5 = st.columns(3)
                budget = c3.number_input("Starting budget (₹)", min_value=0, step=5000, value=_number_default(profile, "budget"), placeholder="0")
                location = c4.text_input("City and state", value=profile.get("location", ""), placeholder="e.g. Pune, Maharashtra")
                funding_amount = c5.number_input("Funding needed (₹)", min_value=0, step=5000, value=_number_default(profile, "funding_amount"), placeholder="0", help="Optional. Enter an amount to request funding guidance.")
                with st.expander("Optional financial planning inputs"):
                    f1, f2, f3, f4 = st.columns(4)
                    planned_units = f1.number_input("Planned units", min_value=0, step=10, value=_number_default(profile, "planned_units"), placeholder="0")
                    cost_per_unit = f2.number_input("Cost per unit (₹)", min_value=0, step=10, value=_number_default(profile, "cost_per_unit"), placeholder="0")
                    selling_price = f3.number_input("Selling price per unit (₹)", min_value=0, step=10, value=_number_default(profile, "selling_price"), placeholder="0")
                    fixed_expenses = f4.number_input("Fixed expenses (₹)", min_value=0, step=500, value=_number_default(profile, "fixed_expenses"), placeholder="0")
                submitted = st.form_submit_button("Create my startup roadmap  →", type="primary", use_container_width=True)
            if submitted and request.strip():
                updated = {
                    **profile,
                    "journey": "startup",
                    "business_idea": request,
                    "business_stage": stage,
                    "sector": sector,
                    "budget": budget or 0,
                    "location": location,
                    "funding_amount": funding_amount or 0,
                    "planned_units": planned_units or 0,
                    "cost_per_unit": cost_per_unit or 0,
                    "selling_price": selling_price or 0,
                    "fixed_expenses": fixed_expenses or 0,
                }
                st.session_state.profile = updated
                _run_plan(updated, coordinator, request, "startup", "startup")
    with right:
        with st.container(border=True):
            st.markdown("#### 💡 Quick insight")
            st.write("A strong business idea solves a real problem. Start by talking to potential customers before making a large investment.")
    _show_result(integration_notices, "startup")


def render_discovery(profile: dict[str, Any], coordinator: Any, integration_notices: list[str]) -> None:
    _hero("AI-POWERED BUSINESS DISCOVERY", "Discover the business", "that’s right for you.", "Your skills, interests, resources and ambitions can become your next business opportunity. Let’s find a good fit.", "🔎")
    form_col, help_col = st.columns([2.2, 1], gap="medium")
    with form_col:
        with st.container(border=True):
            st.markdown("### Founder discovery profile")
            st.caption("You don’t need a business idea yet. Tell us what you bring, and we’ll suggest realistic options.")
            skills = st.text_input("What are you good at?", value=profile.get("skills", ""), placeholder="e.g. cooking, sales, teaching, design")
            interests = st.text_input("What do you enjoy?", placeholder="e.g. food, technology, working with children")
            education = st.text_input("Education or work experience", placeholder="e.g. commerce graduate, 3 years in retail")
            c1, c2 = st.columns(2)
            budget = c1.number_input("Available investment (₹)", min_value=0, step=5000, value=_number_default(profile, "budget"), placeholder="0", key="discovery_budget")
            location = c2.text_input("Your location", value=profile.get("location", ""), placeholder="City, state", key="discovery_location")
            time = st.selectbox("Time you can commit", ["Part-time", "Full-time", "Weekends", "Flexible"])
            request = f"Suggest low-investment business ideas for someone skilled in {skills or 'areas to be explored'}, interested in {interests or 'discovering opportunities'}, with experience in {education or 'to be discussed'}, a budget of ₹{budget}, based in {location or 'India'}. Available time: {time}."
            if st.button("Discover business ideas  →", type="primary", use_container_width=True, key="discover_go"):
                discovery_profile = {
                    **profile,
                    "journey": "discovery",
                    "business_stage": "Not started",
                    "skills": skills,
                    "interests": interests,
                    "education": education,
                    "available_time": time,
                    "budget": budget or 0,
                    "location": location,
                }
                for stale_key in ("business_idea", "funding_amount", "planned_units", "cost_per_unit", "selling_price", "fixed_expenses"):
                    discovery_profile.pop(stale_key, None)
                st.session_state.profile = discovery_profile
                _run_plan(discovery_profile, coordinator, request, "startup", "discovery")
    with help_col:
        with st.container(key="discovery_examples", border=True):
            st.markdown("#### Example questions")
            st.html("""
            <div class="discovery-example">What can I start from home with ₹10,000?</div>
            <div class="discovery-example">Which of my skills could earn income?</div>
            """)
    _show_result(integration_notices, "discovery")


def render_growth(profile: dict[str, Any], coordinator: Any, integration_notices: list[str]) -> None:
    _hero("AI-POWERED BUSINESS INTELLIGENCE & GROWTH", "Let’s make your business", "stronger.", "Understand your performance, uncover problems and find the next practical opportunity for growth.", "📈")
    st.markdown("### Analyze your sales and inventory")
    st.caption("The growth agents calculate revenue trends, gross profit, stock cover, reorder quantities and suggested actions from your CSV.")
    st.download_button(
        "Download CSV template",
        data="date,product,units_sold,unit_price,unit_cost,stock,lead_time_days\n",
        file_name="helavith_sales_inventory_template.csv",
        mime="text/csv",
        key="growth_csv_template",
    )
    with st.container(border=True):
        with st.form("growth_intake"):
            business_name = st.text_input("Business name", placeholder="Your business")
            c1, c2 = st.columns(2)
            sector = c1.text_input("Industry", value=profile.get("sector", ""), placeholder="Food, retail, services…")
            location = c2.text_input("City and state", value=profile.get("location", ""), placeholder="e.g. Pune, Maharashtra")
            uploaded_csv = st.file_uploader(
                "Sales and inventory CSV",
                type=["csv"],
                help="Required columns: date, product, units_sold, unit_price, unit_cost, stock, lead_time_days. Use YYYY-MM-DD dates and one row per product per month.",
            )
            goal = st.text_area("What would you like to improve? (optional)", placeholder="e.g. Sales are flat and inventory costs are rising…", height=80)
            submitted = st.form_submit_button("Analyze my business  →", type="primary", use_container_width=True)
        if submitted:
            if uploaded_csv is None:
                st.warning("Upload your sales and inventory CSV before running the growth analysis.")
            else:
                updated = {
                    **profile,
                    "journey": "growth",
                    "business_stage": "Already operating",
                    "business_name": business_name,
                    "sector": sector,
                    "location": location,
                    "growth_csv_bytes": uploaded_csv.getvalue(),
                }
                st.session_state.profile = updated
                request = f"Analyze sales and inventory for {business_name or 'my business'}; industry: {sector}; location: {location}. Goal: {goal or 'identify practical growth opportunities'}"
                _run_plan(updated, coordinator, request, "growth", "growth")
    _show_result(integration_notices, "growth")
