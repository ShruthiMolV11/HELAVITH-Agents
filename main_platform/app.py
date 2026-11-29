"""Streamlit entry point for Helavith."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from main_platform.config import APP_NAME, TAGLINE
from main_platform.database import load_history, save_profile
from main_platform.integration import build_coordinator
from main_platform.ui.screens import render_discovery, render_growth, render_home, render_startup
from main_platform.ui.theme import apply_theme

st.set_page_config(page_title=APP_NAME, page_icon="📈", layout="wide", initial_sidebar_state="expanded")

VALID_PAGES = {"home", "startup", "discovery", "growth"}

if "page" not in st.session_state:
    st.session_state.page = "home"
if "profile" not in st.session_state:
    st.session_state.profile = {"name": "", "email": "", "business_stage": "Not started", "sector": "", "skills": "", "budget": 0, "location": ""}

if st.session_state.get("theme_style_version") != 4:
    st.session_state.theme = "Dark"
    st.session_state.theme_style_version = 4
if st.session_state.page not in VALID_PAGES:
    st.session_state.page = "home"

apply_theme(st.session_state.theme)

with st.container(key="site_header"):
    brand, controls = st.columns([6.5, 3.5], vertical_alignment="center", gap="small")
    with brand:
        st.html(f"""
        <div class="brand-lockup">
          <svg class="brand-mark" viewBox="0 0 48 48" role="img" aria-label="{APP_NAME} logo">
            <path d="M24 39V22M24 29C14 29 10 23 9 15c9 0 15 4 15 14M24 23C24 12 30 7 40 6c0 10-5 17-16 17" fill="none" stroke="#10b59a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M16 40h16" fill="none" stroke="#10b59a" stroke-width="3" stroke-linecap="round"/>
          </svg>
          <span class="brand-copy"><b><span>Hela</span>vith</b><small>{TAGLINE}</small></span>
        </div>
        """)
    with controls:
        theme_slot, account_slot = st.columns([2, 2.4], vertical_alignment="center", gap="small")
        with theme_slot:
            with st.container(key="theme_switch"):
                light_col, dark_col = st.columns(2, gap=None)
                with light_col:
                    if st.button("☀️  Light", key="theme_light", use_container_width=True, type="primary" if st.session_state.theme == "Light" else "secondary"):
                        st.session_state.theme = "Light"
                        st.rerun()
                with dark_col:
                    if st.button("☾  Dark", key="theme_dark", use_container_width=True, type="primary" if st.session_state.theme == "Dark" else "secondary"):
                        st.session_state.theme = "Dark"
                        st.rerun()
        with account_slot:
            account = st.session_state.profile
            with st.popover("♙  Log in / Sign up", use_container_width=True):
                st.markdown(f"### Your {APP_NAME} profile")
                st.caption("Save your details to personalize your business journey.")
                with st.form("account_form"):
                    account_name = st.text_input("Name", value=account.get("name", ""), placeholder="Your name")
                    account_email = st.text_input("Email", value=account.get("email", ""), placeholder="you@example.com")
                    if st.form_submit_button("Continue", type="primary", use_container_width=True):
                        if account_name.strip() and account_email.strip():
                            st.session_state.profile = {**account, "name": account_name.strip(), "email": account_email.strip()}
                            save_profile(st.session_state.profile)
                            st.success("Profile saved on this device.")
                        else:
                            st.warning("Enter your name and email to continue.")

if st.session_state.page != "home":
    if st.button("←  Back to home", key="back_to_home", type="secondary"):
        st.session_state.page = "home"
        st.rerun()

email = str(st.session_state.profile.get("email", "")).strip()
if st.session_state.page in {"startup", "discovery", "growth"}:
    page = st.session_state.page
    journey_titles = {"startup": "I Have a Business Idea", "discovery": "I Want to Discover an Idea", "growth": "I Already Have a Business"}
    with st.sidebar:
        st.html("""
        <div class="history-brand" aria-label="Helavith, Your AI Business Partner">
          <svg class="history-brand-mark" viewBox="0 0 48 48" aria-hidden="true">
            <path d="M24 39V22M24 29C14 29 10 23 9 15c9 0 15 4 15 14M24 23C24 12 30 7 40 6c0 10-5 17-16 17" fill="none" stroke="#2CDBC7" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M16 40h16" fill="none" stroke="#2CDBC7" stroke-width="3" stroke-linecap="round"/>
          </svg>
          <div><div class="history-brand-name"><span>Hela</span>vith</div><small>Your AI Business Partner</small></div>
        </div>
        """)
        st.markdown("### Your history")
        st.caption(journey_titles[page])
        history = load_history(email, page) if email else []
        if not email:
            st.caption("Add your email under Log in / Sign up to save and view this journey’s history.")
        elif not history:
            st.caption("Your completed sessions will appear here.")
        for item in history[:30]:
            prefixes = {"startup": "Idea: ", "discovery": "Search: ", "growth": "Business: "}
            title = str(item.get("title", "Business plan"))
            label = f"{prefixes[page]}{title}"
            label = label if len(label) <= 42 else label[:39] + "…"
            if st.button(label, key=f"history_{item.get('id')}", use_container_width=True, help=f"{item.get('created_at', '')[:10]}"):
                st.session_state.active_history_id = item.get("id")
                st.session_state.page = page
                st.rerun()


@st.cache_resource(show_spinner=False)
def get_coordinator_bundle():
    """Load integration adapters once instead of on every UI rerun."""
    return build_coordinator()


coordinator, integration_notices = get_coordinator_bundle()
profile = st.session_state.profile
if st.session_state.page == "home":
    render_home()
elif st.session_state.page == "startup":
    render_startup(profile, coordinator, integration_notices)
elif st.session_state.page == "discovery":
    render_discovery(profile, coordinator, integration_notices)
else:
    render_growth(profile, coordinator, integration_notices)

st.html("<footer class='site-footer'>Built for your next business step. <b>Start small. Grow with clarity.</b></footer>")
