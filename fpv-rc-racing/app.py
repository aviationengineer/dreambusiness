"""FPV RC Racing — Mall Micro-Racing Attraction. Original illustrations only."""
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"
VIDEO = "https://youtube.com/shorts/y95_IcpMv4c"
st.set_page_config(page_title="FPV RC Racing — Mall Micro-Racing", page_icon="🏎️", layout="wide")

SECTIONS = [
    ("Concept", "track", "The 15 m² Miniature Track",
     "As shown in the video: a detailed miniature racetrack in about 15 square metres inside a "
     "shopping mall. Real mini cars race on a physical track with curbs, scenery and grandstands — "
     "not a video game.",
     "Confirmed: 15 m² setup, real mini cars, mall setting"),
    ("Concept", "cockpits", "Racing-Seat Cockpits — HD FPV View",
     "Customers sit in racing-seat cockpits with steering wheel and pedals, driving through an HD "
     "camera mounted on their car. You see exactly what the car sees, at track level, in real time.",
     "Confirmed: racing-seat cockpits, HD camera FPV"),
    ("Concept", "race", "Up to 8 Racers at Once",
     "Multiplayer heats with up to eight drivers battling on the same track — drifting, passing, "
     "and racing for position while spectators watch from the edge and film it.",
     "Confirmed: up to eight racers at once"),
    ("Business", "mall", "Mall Kiosk Footprint",
     "The pitch in the video: small footprint means lower rent and simple upkeep. Our Calgary "
     "adaptation puts the track in a mall kiosk or dead corner where foot traffic already flows — "
     "Pacific Place Mall kiosks were listed at $3,000–$4,000/month in Dec 2026.",
     "Confirmed: lower rent / simple upkeep claim · Inferred: Calgary kiosk plan"),
    ("Business", "kit", "Ready-to-Use Kit from China",
     "Ready-to-use kits are already available in China while the niche is relatively open "
     "elsewhere. Comparable supplier quotes (MIXR FPV Sandbox Racing, Nov–Dec 2026) run about "
     "US$19k–32k for 4–8 players, factory-direct — verify landed cost, spares, warranty and "
     "Canadian radio compliance before ordering.",
     "Confirmed: kits available in China · Comparable quote: US$19k–32k"),
    ("Business", "customers", "Who Pays to Race?",
     "Families with kids, teens in groups, shoppers killing time, birthday parties and corporate "
     "events. The spectacle is the marketing: passersby stop, watch, film — and become the next "
     "heat's racers.",
     "Inferred: Calgary customer segments and pricing"),
    ("Numbers", "economics", "Unit Economics at a Glance",
     "Illustrative Calgary model: $12 per racer per 5-minute heat, about $10,500/month fixed "
     "costs (rent, one operator, insurance, maintenance). Break-even is roughly 32 racers a day — "
     "four full 8-player heats. At 60 racers/day the model shows about $9,300/month operating "
     "profit before tax; at 20/day it loses money. Location decides this business.",
     "Inferred: all pricing and cost assumptions — see brief"),
    ("Numbers", "launch", "30-Day Launch Path",
     "Week 1: supplier quotes and mall shortlist. Week 2: sign short-term lease, order kit, "
     "licences and insurance. Weeks 3–4: assemble, test, soft-open with promos and a league "
     "night. Track racers per day against the 32/day break-even line from day one.",
     "Inferred: launch plan estimate"),
]

STARTUP = [
    ("FPV racing kit, 8 players (comparable quote US$19k–32k)", 27000, 45000),
    ("Shipping, duty, brokerage from China", 5000, 10000),
    ("Installation, signage, barriers, lighting", 4000, 9000),
    ("POS, booking/payment setup, extra screens/speakers", 2000, 4000),
    ("Lease deposit + first month (mall kiosk)", 6000, 9000),
    ("Business licence, insurance, legal/accounting", 3000, 6000),
    ("Spare cars, batteries, tyres, parts stock", 3000, 6000),
    ("Opening marketing", 2000, 5000),
    ("Contingency (~10%)", 5000, 9000),
]

if "section" not in st.session_state:
    st.session_state.section = 0

st.title("🏎️ FPV RC Racing — Mall Micro-Racing Attraction")
st.markdown(f"**Video reference:** [{VIDEO}]({VIDEO}) — “China's RC races reshape mall "
            "entertainment.” This page documents the format **as shown in the video**; the Calgary "
            "business plan, pricing and costs are a clearly-labelled *inferred* adaptation.")
st.caption("Original illustrations only — no video frames. Costs are CAD estimates for Calgary 2026, "
           "not quotes and not a guarantee of income.")

with st.sidebar:
    st.header("Explore the business")
    st.markdown(f"[▶ Watch the reference Short]({VIDEO})")
    names = [s[2] for s in SECTIONS]
    pick = st.selectbox("Go to a section", names, index=st.session_state.section)
    if names.index(pick) != st.session_state.section:
        st.session_state.section = names.index(pick)
        st.rerun()
    col1, col2 = st.columns(2)
    if col1.button("← Prev") and st.session_state.section > 0:
        st.session_state.section -= 1
        st.rerun()
    if col2.button("Next →") and st.session_state.section < len(SECTIONS) - 1:
        st.session_state.section += 1
        st.rerun()

group, asset, title, body, tag = SECTIONS[st.session_state.section]
st.subheader(f"{group} · Section {st.session_state.section + 1} of {len(SECTIONS)}")
st.header(title)
svg_path = ASSETS / f"{asset}.svg"
if svg_path.exists():
    st.image(str(svg_path), use_container_width=True)
st.write(body)
st.info(tag)

st.divider()
st.header("Startup cost estimate — Calgary (CAD)")
rows = [{"Item": n, "Low ($)": f"{lo:,}", "High ($)": f"{hi:,}"} for n, lo, hi in STARTUP]
rows.append({"Item": "TOTAL", "Low ($)": f"{sum(r[1] for r in STARTUP):,}",
             "High ($)": f"{sum(r[2] for r in STARTUP):,}"})
st.table(rows)

st.header("Break-even math (illustrative)")
st.markdown(
    "- Ticket: **$12** per racer per heat · variable cost ~$1 · contribution **$11**\n"
    "- Fixed costs ≈ **$10,500/month** (rent $3,500 + operator $5,400 + insurance/misc $900 + maintenance $700)\n"
    "- **Break-even ≈ 955 racers/month ≈ 32/day** — four full 8-player heats daily\n"
    "- 60 racers/day → ≈ $9,300/month operating profit before tax · 20/day → loses ~$3,900/month\n"
    "- Capacity ceiling: 8 seats × ~6 heats/hour × 10 h = 480 racers/day theoretical"
)
st.caption("Full brief: BUSINESS_BRIEF.md in this repo folder. No income is guaranteed — "
           "foot traffic and location decide this business.")
