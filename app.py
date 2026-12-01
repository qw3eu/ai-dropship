import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Dropshipping Product Scout", page_icon="🛍️", layout="wide")

st.title("🛍️ AI Dropshipping Product Scout")
st.caption("A starter tool for evaluating product ideas. Scores are rule-based estimates, not guaranteed predictions.")

with st.sidebar:
    st.header("Product details")
    name = st.text_input("Product name", "Portable Blender")
    cost = st.number_input("Supplier cost (€)", min_value=0.0, value=12.0, step=0.5)
    shipping = st.number_input("Shipping cost (€)", min_value=0.0, value=3.0, step=0.5)
    price = st.number_input("Planned selling price (€)", min_value=0.0, value=34.99, step=0.5)
    ad_cost = st.number_input("Estimated ad cost per sale (€)", min_value=0.0, value=8.0, step=0.5)
    demand = st.slider("Demand evidence", 1, 5, 3, help="1 = weak evidence, 5 = strong evidence")
    competition = st.slider("Competition level", 1, 5, 3, help="1 = low competition, 5 = very crowded")
    wow = st.slider("Visual/demo appeal", 1, 5, 4)
    solve = st.slider("Problem-solving value", 1, 5, 3)

total_cost = cost + shipping + ad_cost
profit = price - total_cost
margin = (profit / price * 100) if price > 0 else 0
markup = ((price - cost - shipping) / (cost + shipping) * 100) if (cost + shipping) > 0 else 0

# Transparent heuristic score: demand, creative appeal and problem-solving help;
# competition reduces the score. Profitability is scored separately.
market_score = round((demand * 20 + wow * 15 + solve * 15 + (6 - competition) * 10) / 6)
profit_score = max(0, min(100, round((margin / 40) * 100)))
overall = round(market_score * 0.6 + profit_score * 0.4)

a, b, c, d = st.columns(4)
a.metric("Estimated profit / sale", f"€{profit:.2f}")
b.metric("Estimated profit margin", f"{margin:.1f}%")
c.metric("Market potential score", f"{market_score}/100")
d.metric("Overall opportunity score", f"{overall}/100")

st.subheader("Product assessment")
if price <= 0:
    st.error("Set a selling price above €0.")
elif profit <= 0:
    st.warning("This product currently has no estimated profit after the costs entered.")
elif margin < 15:
    st.warning("Estimated margin is quite thin. Review pricing, supplier cost and advertising costs.")
elif overall >= 70:
    st.success("Promising starting hypothesis. Validate demand and supplier quality before spending on ads.")
else:
    st.info("Worth researching further. Improve the economics or gather stronger demand evidence.")

st.write(f"**Product:** {name}")
st.write(f"**Estimated landed cost before ads:** €{cost + shipping:.2f}")
st.write(f"**Estimated break-even selling price including ads:** €{total_cost:.2f}")
st.write(f"**Markup before advertising:** {markup:.1f}%")

st.subheader("What to validate next")
checks = [
    "Check whether people are actively searching for this product.",
    "Compare at least three suppliers and verify delivery times.",
    "Order a sample and inspect product quality.",
    "Check competitor prices, reviews and product claims.",
    "Calculate payment fees, returns, taxes and other operating costs.",
    "Test several ad creatives with a small, controlled budget."
]
for item in checks:
    st.checkbox(item)

st.caption("This starter app does not scrape stores, place orders, or connect to advertising accounts. Scores depend on the estimates you enter.")
