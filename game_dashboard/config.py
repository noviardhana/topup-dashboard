"""Application configuration: constants, palette, source-sheet column names, and CSS."""

from __future__ import annotations

WORKSHEET_NAME = "Hoyoverse"
GAME_ORDER = ("Genshin", "HSR")
BOOSTING_CATEGORY = "Boosting"
RECURRING_SERVICES = ("VIP IT", "VIP Spiral", "Stygian Onslaught")
BENCHMARK_LOOKBACK_MONTHS = 24
RECOMMENDATION_LOOKBACK_MONTHS = 12
MINIMUM_ENTITY_TRANSACTIONS = 2
MINIMUM_PEER_ENTITIES = 2
RECENCY_HALF_LIFE_DAYS = 365.25
HIGH_PRIORITY_RELATIVE_THRESHOLD = 0.70
MEDIUM_PRIORITY_RELATIVE_THRESHOLD = 0.30
COLOUR_PALETTE = (
    "#56B4E9",  # sky blue
    "#E69F00",  # amber
    "#009E73",  # green
    "#CC79A7",  # pink
    "#F0E442",  # yellow
    "#D55E00",  # vermilion
    "#3D6FE0",  # blue
    "#B388FF",  # violet
    "#A6ACB5",  # grey
    "#7FD1B9",  # mint
)
CATEGORY_COLOURS = {
    "Genshin": "#56B4E9",
    "HSR": "#E69F00",
    BOOSTING_CATEGORY: "#CC79A7",
}
SAVINGS_COLOUR = "#009E73"
OVERPAY_COLOUR = "#D55E00"
LINE_COLOUR = "#9AA4B2"  # neutral colour for average / cumulative lines
MATERIAL_ESTIMATE_SHARE = 0.02  # an estimate must reach 2% of 12-month spend to rank High/Medium
RECOMMENDATIONS_SHOWN = 5  # recommendations shown before the rest move into an expander
STRONG_EVIDENCE_THRESHOLD = 0.75
MODERATE_EVIDENCE_THRESHOLD = 0.50
BUDGET_PERIOD_SCALE = {"Month": 1, "Quarter": 3, "Year": 12}  # months per period
PERIOD_OPTIONS = {
    "Monthly": "Month",
    "Quarterly": "Quarter",
    "By patch": "Patch",
    "Yearly": "Year",
}
SUMMARY_PERIOD_OPTIONS = {
    label: value for label, value in PERIOD_OPTIONS.items() if value != "Patch"
}
SOURCE_REFERENCE_COLUMN = "70% Value"
SOURCE_SHOP_COLUMN = "Toko"
SOURCE_DESCRIPTION_COLUMN = "Keterangan"
SOURCE_PROVIDER_COLUMN = "Joki"
DASHBOARD_CSS = """
<style>
    .block-container { padding-top: 4rem; }
    .dashboard-header {
        padding: 1.4rem 1.6rem;
        margin: 0 0 1.25rem 0;
        border-radius: 18px;
        color: #fff;
        background: linear-gradient(120deg, #2B3A8F 0%, #3D6FE0 55%, #7B5CD6 100%);
        box-shadow: 0 10px 28px rgba(61, 111, 224, 0.25);
    }
    .dashboard-eyebrow {
        margin-bottom: 0.25rem;
        font-size: 0.70rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        opacity: 0.85;
    }
    .dashboard-title { font-size: 1.85rem; font-weight: 800; line-height: 1.25; }
    .dashboard-subtitle { margin-top: 0.35rem; font-size: 0.85rem; opacity: 0.88; }
    .kpi-card {
        min-height: 112px;
        padding: 0.9rem 1.05rem;
        margin-bottom: 0.7rem;
        border: 1px solid rgba(140, 150, 165, 0.22);
        border-top: 3px solid #3D6FE0;
        border-radius: 14px;
        background: linear-gradient(160deg, rgba(61, 111, 224, 0.10), rgba(140, 150, 165, 0.04));
        box-shadow: 0 4px 14px rgba(20, 30, 60, 0.08);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .kpi-card:hover { transform: translateY(-2px); box-shadow: 0 8px 22px rgba(20, 30, 60, 0.14); }
    .kpi-card.good {
        border-top-color: #009E73;
        background: linear-gradient(160deg, rgba(0, 158, 115, 0.13), rgba(140, 150, 165, 0.04));
    }
    .kpi-card.bad {
        border-top-color: #D55E00;
        background: linear-gradient(160deg, rgba(213, 94, 0, 0.13), rgba(140, 150, 165, 0.04));
    }
    .kpi-label {
        margin-bottom: 0.3rem;
        font-size: 0.70rem;
        font-weight: 600;
        letter-spacing: 0.05em;
        opacity: 0.72;
        text-transform: uppercase;
    }
    .kpi-value { font-size: 1.35rem; font-weight: 800; line-height: 1.35; overflow-wrap: break-word; }
    .kpi-caption { min-height: 1rem; margin-top: 0.2rem; font-size: 0.73rem; opacity: 0.68; }
    [role="tab"] { padding: 0.4rem 1rem; border-radius: 999px; }
    [role="tab"][aria-selected="true"] { background: rgba(61, 111, 224, 0.16); font-weight: 700; }
    div[data-testid="stPlotlyChart"], div[data-testid="stDataFrame"] {
        border: 1px solid rgba(140, 150, 165, 0.20);
        border-radius: 14px;
        box-shadow: 0 4px 14px rgba(20, 30, 60, 0.06);
    }
    div[data-testid="stPlotlyChart"] { overflow: hidden; }
</style>
"""
