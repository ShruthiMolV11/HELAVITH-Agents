"""Shared application styling for the Helavith light and dark themes."""

import streamlit as st


def apply_theme(theme: str) -> None:
    dark = theme == "Dark"
    if dark:
        bg, card, card2, elevated = "#172A2B", "#203738", "#294344", "#294344"
        text, muted, border, accent = "#EAF4F2", "#A8C2BF", "#365253", "#10B59A"
        field_border = "#496361"
        nav_shell, hover = "#203738", "#294344"
        toggle_border = "#496361"
        toggle_shell = "#0b3435"
        brand_primary, brand_rest, brand_tagline = "#2CDBC7", "#FFFFFF", "#B8D8D4"
        color_scheme = "dark"
    else:
        # Preserve the existing light theme.
        bg, card, card2, elevated = "#f5f8f7", "#ffffff", "#eaf7f4", "#ffffff"
        text, muted, border, accent = "#14243a", "#64748b", "#d9e8e6", "#16a085"
        field_border = "#cbd5d1"
        nav_shell, hover = "#f2f8f6", "#e2f3ee"
        toggle_border = "#cbded9"
        toggle_shell = "#f1f7f5"
        brand_primary, brand_rest, brand_tagline = "#0FAE98", "#14243A", "#64748B"
        color_scheme = "light"
    light_input_css = "" if dark else """
    [data-testid="stAppViewContainer"] [data-baseweb="input"] div,
    [data-testid="stAppViewContainer"] [data-baseweb="textarea"] div,
    [data-testid="stAppViewContainer"] [data-baseweb="select"] > div,
    [data-testid="stPopoverBody"] [data-baseweb="input"] div,
    [data-testid="stPopoverBody"] [data-baseweb="textarea"] div,
    [data-testid="stPopoverBody"] [data-baseweb="select"] > div,
    [data-baseweb="popover"] [data-baseweb="input"] div,
    [data-baseweb="popover"] [data-baseweb="textarea"] div,
    [data-baseweb="popover"] [data-baseweb="select"] > div {
      background:#fff!important;background-color:#fff!important;color:#000!important;box-shadow:none!important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="input"] > div,
    [data-testid="stAppViewContainer"] [data-baseweb="textarea"] > div,
    [data-testid="stAppViewContainer"] [data-baseweb="select"] > div,
    [data-testid="stPopoverBody"] [data-baseweb="input"] > div,
    [data-testid="stPopoverBody"] [data-baseweb="textarea"] > div,
    [data-testid="stPopoverBody"] [data-baseweb="select"] > div,
    [data-baseweb="popover"] [data-baseweb="input"] > div,
    [data-baseweb="popover"] [data-baseweb="textarea"] > div,
    [data-baseweb="popover"] [data-baseweb="select"] > div {
      border:1px solid var(--field-border)!important;box-shadow:none!important;outline:none!important;
    }
    [data-baseweb="input"] > div:focus-within,[data-baseweb="textarea"] > div:focus-within,
    [data-baseweb="select"] > div:focus-within {
      border:1px solid var(--field-border)!important;box-shadow:none!important;outline:none!important;
    }
    [data-baseweb="input"] > div > div,[data-baseweb="textarea"] > div > div {border:0!important;box-shadow:none!important;}
    [data-testid="stAppViewContainer"] input:not([type="checkbox"]),
    [data-testid="stAppViewContainer"] textarea,
    [data-testid="stPopoverBody"] input:not([type="checkbox"]),
    [data-testid="stPopoverBody"] textarea,
    [data-baseweb="popover"] input:not([type="checkbox"]),
    [data-baseweb="popover"] textarea {
      background:#fff!important;background-color:#fff!important;color:#000!important;-webkit-text-fill-color:#000!important;
      caret-color:#000!important;border:0!important;outline:0!important;box-shadow:none!important;
    }
    [data-testid="stAppViewContainer"] input::placeholder,[data-testid="stAppViewContainer"] textarea::placeholder,
    [data-testid="stPopoverBody"] input::placeholder,[data-testid="stPopoverBody"] textarea::placeholder,
    [data-baseweb="popover"] input::placeholder,[data-baseweb="popover"] textarea::placeholder {
      color:#000!important;-webkit-text-fill-color:#000!important;opacity:1!important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="select"] [role="combobox"],
    [data-testid="stPopoverBody"] [data-baseweb="select"] [role="combobox"],
    [data-baseweb="popover"] [data-baseweb="select"] [role="combobox"] {
      background:#fff!important;color:#000!important;-webkit-text-fill-color:#000!important;border:0!important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="select"] > div > div,
    [data-testid="stPopoverBody"] [data-baseweb="select"] > div > div,
    [data-baseweb="popover"] [data-baseweb="select"] > div > div {
      background:#fff!important;background-color:#fff!important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="select"] svg,
    [data-testid="stPopoverBody"] [data-baseweb="select"] svg,
    [data-baseweb="popover"] [data-baseweb="select"] svg {
      color:#000!important;fill:#000!important;stroke:#000!important;
    }
    [data-testid="stAppViewContainer"] [data-testid="stNumberInput"] button,
    [data-testid="stPopoverBody"] [data-testid="stNumberInput"] button,
    [data-baseweb="popover"] [data-testid="stNumberInput"] button {
      background:#fff!important;color:#000!important;border-color:#111!important;
    }
    [data-testid="stPopoverBody"],[data-baseweb="popover"] {background:#fff!important;color:#000!important;}
    [data-testid="stPopoverBody"] *,[data-baseweb="popover"] * {color:#000!important;}
    [data-testid="stFileUploader"] section,[data-testid="stFileUploaderDropzone"] {
      background:#fff!important;background-color:#fff!important;color:#14243a!important;border:1px dashed #64748b!important;border-radius:10px!important;
    }
    [data-testid="stFileUploader"] small,[data-testid="stFileUploader"] span,[data-testid="stFileUploader"] p {
      color:#14243a!important;-webkit-text-fill-color:#14243a!important;
    }
    [data-testid="stFileUploader"] button {background:#fff!important;color:#14243a!important;border:1px solid #64748b!important;}
    [data-testid="stFileUploader"] button:hover {background:#eaf7f4!important;border-color:#10B59A!important;}
    .st-key-startup_chat_card [data-testid="stMarkdownContainer"] code {
      display:inline-block;background:#073B3B!important;color:#fff!important;-webkit-text-fill-color:#fff!important;
      border:1px solid #145653;border-radius:999px;padding:5px 10px;font-size:12px;white-space:normal;
    }
    .st-key-startup_chat_card [data-testid="stExpander"],
    .st-key-startup_chat_card [data-testid="stExpander"] summary,
    .st-key-startup_chat_card [data-testid="stExpander"] [data-testid="stExpanderHeader"] {
      background:#eaf7f4!important;color:#14243a!important;-webkit-text-fill-color:#14243a!important;
    }
    .st-key-startup_chat_card [data-testid="stExpander"] [data-testid="stExpanderDetails"] {background:#fff!important;color:#14243a!important;}
    [data-testid="stPopoverBody"] button[kind="primary"],[data-baseweb="popover"] button[kind="primary"],
    [data-testid="stPopoverBody"] button[data-testid="stBaseButton-primary"],[data-baseweb="popover"] button[data-testid="stBaseButton-primary"] {
      color:#fff!important;-webkit-text-fill-color:#fff!important;
    }
    """

    st.html(f"""
    <style>
    :root {{
      color-scheme:{color_scheme};
      --bg:{bg}; --card:{card}; --card2:{card2}; --elevated:{elevated};
      --ink:{text}; --muted:{muted}; --line:{border}; --teal:{accent};
      --hover:{hover}; --nav-shell:{nav_shell}; --toggle-border:{toggle_border}; --toggle-shell:{toggle_shell}; --field-border:{field_border};
      --toggle-active-bg:#10B59A; --toggle-active-border:#10B59A;
      --brand-primary:{brand_primary}; --brand-rest:{brand_rest}; --brand-tagline:{brand_tagline};
    }}
    html,body,.stApp,[data-testid="stAppViewContainer"] {{ background:var(--bg)!important;color:var(--ink)!important; }}
    body,.stApp,button,input,textarea,select {{ font-family:'Aptos','Segoe UI',Arial,sans-serif!important; }}
    [data-testid="stHeader"] {{ background:var(--bg)!important; }}
    [data-testid="stSidebar"] {{ background:#073B3B!important;border-right:1px solid #145653; }}
    [data-testid="stSidebar"] > div:first-child {{ background:#073B3B!important; }}
    [data-testid="stSidebarCollapsedControl"], [data-testid="collapsedControl"],
    [data-testid="stSidebarCollapseButton"], [data-testid="stHeader"] button[kind="header"] {{
      background:#073B3B!important;color:#fff!important;border:1px solid #145653!important;border-radius:0 0 9px 0!important;
    }}
    [data-testid="stSidebarCollapsedControl"] svg, [data-testid="collapsedControl"] svg,
    [data-testid="stSidebarCollapseButton"] svg, [data-testid="stHeader"] button[kind="header"] svg {{ color:#fff!important;stroke:#fff!important; }}
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {{ color:#fff!important; }}
    [data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,[data-testid="stSidebar"] h4,[data-testid="stSidebar"] p {{ color:#fff!important; }}
    [data-testid="stSidebar"] [data-testid="stButton"] button {{ min-height:42px;text-align:left!important;justify-content:flex-start!important;background:#0b4a48!important;color:#fff!important;border:1px solid #216b65!important;border-radius:11px!important;font-size:12px!important;overflow:hidden;text-overflow:ellipsis;white-space:nowrap; }}
    [data-testid="stSidebar"] [data-testid="stButton"] button:hover {{ background:#12605a!important;border-color:#2CDBC7!important;color:#fff!important; }}
    .history-brand {{ display:flex;align-items:center;gap:9px;padding:4px 3px 17px;margin-bottom:13px;border-bottom:1px solid #216b65;color:#fff; }}
    .history-brand-mark {{ width:38px;height:38px;flex:0 0 38px; }}
    .history-brand-name {{ color:#fff;font-size:28px;font-weight:600;line-height:1;letter-spacing:-.04em;white-space:nowrap; }}
    .history-brand-name span {{ color:#2CDBC7; }}
    .history-brand small {{ display:block;margin-top:4px;color:#b8d8d4;font-size:9px;white-space:nowrap; }}
    section.main > div.block-container {{ max-width:1440px;padding:1rem clamp(1rem,3vw,2.5rem) 2.5rem; }}
    .st-key-site_header {{ border-bottom:1px solid var(--line);padding:4px 0 10px;margin-bottom:8px; }}
    h1,h2,h3,h4,h5,h6,
    [data-testid="stMarkdownContainer"] h1,[data-testid="stMarkdownContainer"] h2,
    [data-testid="stMarkdownContainer"] h3,[data-testid="stMarkdownContainer"] h4,
    [data-testid="stMarkdownContainer"] h5,[data-testid="stMarkdownContainer"] h6 {{ color:var(--ink)!important;letter-spacing:-.025em; }}
    p,li,label,[data-testid="stMarkdownContainer"] {{ color:var(--ink); }}
    [data-testid="stCaptionContainer"] {{ color:var(--muted)!important; }}

    .brand-lockup {{ display:flex;align-items:center;gap:0;min-height:64px;padding:0;background:transparent!important;border:0!important;border-radius:0;color:var(--brand-rest);white-space:nowrap;width:max-content; }}
    .brand-mark {{ display:none; }}
    .brand-copy b {{ display:block;font-family:'Trebuchet MS','Segoe UI',sans-serif;font-size:53px;font-weight:600;letter-spacing:-.04em;line-height:1;color:var(--brand-rest); }}
    .brand-copy b span {{ color:var(--brand-primary); }}
    .brand-copy small {{ display:block;color:var(--brand-tagline);font-size:10px;font-weight:550;letter-spacing:.01em;margin-top:4px; }}
    .breadcrumb {{ color:var(--muted);font-size:13px;padding:4px 0 12px; }}
    .breadcrumb b {{ color:var(--ink); }}
    .st-key-theme_switch [data-testid="stHorizontalBlock"] {{ display:flex!important;flex-wrap:nowrap!important;align-items:center;gap:0!important;width:max-content!important;padding:2px;background:var(--toggle-shell)!important;border:1px solid var(--toggle-border)!important;border-radius:999px!important; }}
    .st-key-theme_switch [data-testid="column"] {{ min-width:0!important;width:auto!important;flex:0 0 auto!important;padding:0!important; }}
    .st-key-theme_switch [data-testid="stElementContainer"] {{ width:auto!important;flex:0 0 auto!important; }}
    .st-key-theme_switch [data-testid="stButton"],.st-key-theme_switch div.stButton {{ width:auto!important;margin:0!important;padding:0!important; }}
    .st-key-theme_switch button {{ width:auto!important;min-width:60px;min-height:26px;padding:4px 10px!important;border:0!important;border-radius:999px!important;background:transparent!important;color:var(--ink)!important;font-size:12px;font-weight:700;white-space:nowrap;box-shadow:none!important;transition:background-color .16s ease,color .16s ease; }}
    .st-key-theme_switch button[kind="secondary"] {{ background:transparent!important;color:var(--ink)!important;border:0!important; }}
    .st-key-theme_switch button[kind="primary"],.st-key-theme_switch [data-testid="column"] button[kind="primary"] {{ background:var(--toggle-active-bg)!important;color:#fff!important;border:1px solid var(--toggle-active-border)!important;border-radius:999px!important;box-shadow:none!important; }}
    button[data-testid="stPopoverButton"] {{ min-height:36px;background:var(--card)!important;color:var(--ink)!important;border:1px solid var(--line)!important;border-radius:999px!important;font-size:12px;font-weight:650;white-space:nowrap; }}

    .hero {{ background:radial-gradient(circle at 78% 30%,rgba(16,181,154,.18),transparent 30%),linear-gradient(120deg,var(--card),var(--card2));border:1px solid var(--line);border-radius:24px;padding:34px 38px;margin:8px 0 20px;min-height:255px;position:relative;overflow:hidden; }}
    .hero-kicker {{ display:inline-block;background:rgba(16,181,154,.13);color:var(--teal);border-radius:999px;padding:7px 13px;font-size:12px;font-weight:750;margin-bottom:14px; }}
    .hero h1 {{ font-size:clamp(32px,4vw,49px);line-height:1.04;margin:0 0 14px;max-width:720px; }}
    .hero h1 span {{ color:var(--teal); }}
    .hero p {{ color:var(--muted);font-size:16px;max-width:650px;margin:0; }}
    .hero-art {{ position:absolute;right:7%;top:28px;font-size:120px;opacity:.18;filter:saturate(.8); }}
    .st-key-journey_tile_startup,.st-key-journey_tile_discovery,.st-key-journey_tile_growth {{ min-height:188px;padding:17px;background:var(--card);border:1px solid var(--line);border-radius:18px;box-shadow:0 8px 25px rgba(20,55,65,.055); }}
    .st-key-journey_tile_startup [data-testid="stMarkdownContainer"] h4,.st-key-journey_tile_discovery [data-testid="stMarkdownContainer"] h4,.st-key-journey_tile_growth [data-testid="stMarkdownContainer"] h4 {{ margin:0 0 8px;padding:0;color:var(--ink);font-size:17px;line-height:1.2;font-weight:800; }}
    .st-key-journey_tile_startup .journey-description,.st-key-journey_tile_discovery .journey-description,.st-key-journey_tile_growth .journey-description {{ display:block;min-height:54px;margin:0 0 9px;color:var(--muted);font-size:12px;line-height:1.4; }}
    .journey-illustration {{ flex:0 0 84px;width:84px;height:84px;display:grid;place-items:center;background:radial-gradient(circle,#fff6d9 0,#e5f8f3 68%,transparent 69%);border-radius:22px;font-size:54px;line-height:1; }}
    .st-key-journey_tile_startup [data-testid="stButton"] button,.st-key-journey_tile_discovery [data-testid="stButton"] button,.st-key-journey_tile_growth [data-testid="stButton"] button {{ min-height:34px;padding:7px 12px!important;border-radius:999px!important;font-size:11px;font-weight:750; }}
    .st-key-back_to_home button {{ min-height:36px;background:var(--card)!important;color:var(--ink)!important;border:1px solid var(--line)!important;border-radius:999px!important;font-weight:650; }}
    .feature-strip {{ border-top:1px solid var(--line);margin:20px 0;padding:18px 8px;color:var(--muted);font-size:13px;text-align:center; }}
    .section-kicker {{ color:var(--teal);font-weight:800;font-size:12px;letter-spacing:.08em;text-transform:uppercase; }}
    .agent-header {{ display:flex;align-items:center;gap:11px;border-bottom:1px solid var(--line);padding-bottom:13px;margin-bottom:14px; }}
    .agent-avatar {{ width:38px;height:38px;display:grid;place-items:center;border-radius:50%;background:linear-gradient(135deg,#15b99b,#94e9d9);color:#073d43;font-size:20px; }}
    .insight {{ background:var(--card2);border-radius:14px;padding:16px;margin:8px 0;color:var(--ink); }}
    .discovery-example {{ background:var(--card2);color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:13px 14px;margin:10px 0;font-size:13px;line-height:1.45; }}
    .pill {{ display:inline-block;border:1px solid var(--line);color:var(--teal);border-radius:999px;padding:6px 10px;font-size:12px;margin:3px; }}
    [data-testid="stMetric"] {{ background:var(--card)!important;border:1px solid var(--line);border-radius:15px;padding:14px 16px; }}
    [data-testid="stMetricLabel"],[data-testid="stMetricValue"] {{ color:var(--ink)!important; }}
    [data-testid="stExpander"] {{ width:100%;background:var(--card)!important;border:1px solid var(--line)!important;border-radius:14px!important;overflow:hidden;margin:7px 0!important; }}
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] [data-testid="stExpanderHeader"] {{ background:var(--card)!important;color:var(--ink)!important;-webkit-text-fill-color:var(--ink)!important;font-weight:750!important;padding:10px 14px!important; }}
    [data-testid="stExpander"] summary *,
    [data-testid="stExpander"] [data-testid="stExpanderHeader"] * {{ color:var(--ink)!important;-webkit-text-fill-color:var(--ink)!important; }}
    [data-testid="stExpander"] [data-testid="stExpanderDetails"] {{ padding:10px 16px 16px!important;color:var(--ink)!important; }}
    [class*="st-key-report_section_"] {{ display:block!important;width:100%!important;margin:0 0 12px!important; }}
    div.stButton > button[kind="primary"],button[data-testid="stBaseButton-primary"],[data-testid="stFormSubmitButton"] button {{ background:#10B59A!important;border:1px solid #10B59A!important;color:#fff!important;border-radius:999px;font-weight:750; }}
    div.stButton > button[kind="primary"]:hover,button[data-testid="stBaseButton-primary"]:hover,[data-testid="stFormSubmitButton"] button:hover {{ background:#0c9f87!important;border-color:#0c9f87!important;color:#fff!important; }}
    div.stButton > button[kind="secondary"],button[data-testid="stBaseButton-secondary"] {{ background:var(--card)!important;color:var(--ink)!important;border:1px solid var(--line)!important;border-radius:12px;font-weight:600; }}
    div.stButton > button[kind="secondary"]:hover,button[data-testid="stBaseButton-secondary"]:hover {{ background:var(--hover)!important;border-color:var(--teal)!important;color:var(--ink)!important; }}
    [data-baseweb="input"] > div,[data-baseweb="textarea"] > div,[data-baseweb="select"] > div {{ background:var(--card)!important;border:1px solid var(--field-border)!important;border-bottom:1px solid var(--field-border)!important;border-radius:8px!important;box-shadow:none!important;outline:none!important;color:var(--ink)!important; }}
    [data-baseweb="input"] > div::before,[data-baseweb="input"] > div::after,
    [data-baseweb="textarea"] > div::before,[data-baseweb="textarea"] > div::after,
    [data-baseweb="select"] > div::before,[data-baseweb="select"] > div::after {{ border:0!important;border-bottom:0!important;box-shadow:none!important; }}
    [data-baseweb="input"] > div > *,[data-baseweb="textarea"] > div > *,[data-baseweb="select"] > div > * {{ border-bottom:0!important;box-shadow:none!important;outline:0!important; }}
    [data-baseweb="input"] [class*="st-emotion-cache"],[data-baseweb="textarea"] [class*="st-emotion-cache"],
    [data-baseweb="select"] [class*="st-emotion-cache"] {{ border-bottom:0!important;box-shadow:none!important;outline:0!important;line-height:normal!important; }}
    [data-baseweb="input"] > div:focus-within,[data-baseweb="textarea"] > div:focus-within,[data-baseweb="select"] > div:focus-within {{ border-color:var(--teal)!important;box-shadow:0 0 0 1px var(--teal)!important;outline:none!important; }}
    [data-baseweb="input"] > div > div,[data-baseweb="textarea"] > div > div,[data-baseweb="select"] > div > div {{ border:0!important;box-shadow:none!important;outline:none!important; }}
    [data-baseweb="input"] input,[data-baseweb="textarea"] textarea,[data-baseweb="select"] input,[data-testid="stNumberInput"] input {{ background:transparent!important;color:var(--ink)!important;-webkit-text-fill-color:var(--ink)!important;line-height:normal!important; }}
    [data-baseweb="select"] svg {{ fill:var(--muted)!important; }}
    [data-baseweb="popover"] *,[role="listbox"] * {{ color:var(--ink); }}
    [data-testid="stWidgetLabel"] p {{ color:var(--ink)!important; }}
    {light_input_css}
    .site-footer {{ border-top:1px solid var(--line);margin-top:28px;padding:17px 0 6px;color:var(--muted);font-size:12px;text-align:center; }}
    .site-footer b {{ color:var(--teal); }}

    @media(max-width:760px) {{
      .hero {{padding:25px 22px;min-height:220px;}}
      .hero-art {{right:3%;top:20px;font-size:78px;}}
      .st-key-journey_tile_startup,.st-key-journey_tile_discovery,.st-key-journey_tile_growth {{min-height:165px;padding:13px;}}
      .journey-illustration {{width:62px;height:62px;font-size:42px;}}
      .st-key-journey_tile_startup .journey-description,.st-key-journey_tile_discovery .journey-description,.st-key-journey_tile_growth .journey-description {{min-height:0;font-size:11px;}}
      .brand-copy b {{font-size:38px;}}
    }}
    </style>
    """)
