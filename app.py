import streamlit as st

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Protein Impact Tool", layout="wide")

st.title("🥩 Animal Protein Impact Tool")
st.markdown("A decision-support tool to evaluate protein systems across welfare, environment, and public health.")

# -------------------------------
# CREDIT LINE (VISIBLE FOOTER)
# -------------------------------
st.caption("Developed by Anusha Narain | Ahimsa Fellowship (2025–26)")

# -------------------------------
# INPUT OPTIONS
# -------------------------------
protein_options = [
    "Fish (Farmed)", "Fish (Wild)", "Chicken (Broiler)",
    "Eggs (Layer)", "Dairy", "Goat / Mutton",
    "Plant Protein", "Cultivated Meat"
]

system_options = ["Intensive", "Semi-Intensive", "Extensive"]

# -------------------------------
# BASE SCORES
# -------------------------------
welfare_scores = {
    "Fish (Farmed)": 4, "Fish (Wild)": 3,
    "Chicken (Broiler)": 5, "Eggs (Layer)": 5,
    "Dairy": 4, "Goat / Mutton": 3,
    "Plant Protein": 1, "Cultivated Meat": 2
}

environment_scores = {
    "Fish (Farmed)": 5, "Fish (Wild)": 3,
    "Chicken (Broiler)": 4, "Eggs (Layer)": 4,
    "Dairy": 5, "Goat / Mutton": 3,
    "Plant Protein": 2, "Cultivated Meat": 3
}

health_scores = {
    "Fish (Farmed)": 4, "Fish (Wild)": 2,
    "Chicken (Broiler)": 5, "Eggs (Layer)": 4,
    "Dairy": 4, "Goat / Mutton": 3,
    "Plant Protein": 2, "Cultivated Meat": 3
}

# -------------------------------
# FUNCTIONS
# -------------------------------
def adjust_score(score, protein, system):
    if protein in ["Plant Protein", "Cultivated Meat"]:
        return score
    if system == "Intensive":
        score += 1
    elif system == "Extensive":
        score -= 1
    return max(1, min(5, score))

def calculate_scores(protein, system):
    w = adjust_score(welfare_scores[protein], protein, system)
    e = adjust_score(environment_scores[protein], protein, system)
    h = adjust_score(health_scores[protein], protein, system)

    comp = round((w + e + h) / 3, 2)

    if comp <= 2:
        r = "LOW"
    elif comp <= 3:
        r = "MODERATE"
    else:
        r = "HIGH"

    return w, e, h, comp, r

def generate_brief(protein, system, base_risk, risk, dominant):
    return f"""
**Policy Assessment: {protein} ({system})**

The system currently operates under a {base_risk.lower()} risk profile.  
Interventions result in a {risk.lower()} risk outcome.

The dominant risk driver is {dominant.lower()}, indicating where policy attention should be concentrated.

Overall, meaningful risk reduction depends on coordinated interventions across welfare, environmental, and public health domains rather than isolated improvements.
"""

# -------------------------------
# TABS
# -------------------------------
tab1, tab2 = st.tabs(["📊 Risk Analysis", "🧪 Policy Simulator"])

# =========================================================
# TAB 1: BASE ANALYSIS
# =========================================================
with tab1:
    st.info("""
This tool evaluates protein systems across:
• Animal Welfare  
• Environmental Impact  
• Public Health  

Scores range from 1 (low risk) to 5 (high risk).
""")

    protein = st.selectbox("Protein Type", protein_options)
    system = st.selectbox("Production System", system_options)

    w, e, h, comp, risk = calculate_scores(protein, system)

    st.metric("Risk Category", risk)

    st.subheader("🔬 Domain Breakdown")
    st.write(f"Welfare: {w}")
    st.write(f"Environment: {e}")
    st.write(f"Public Health: {h}")
    st.write(f"Composite Score: {comp}")

    # DOMAIN EXPLANATIONS
    st.subheader("🧾 What do these scores mean?")

    if w >= 4:
        st.write("• Welfare: High sentience burden due to confinement or handling.")
    elif w >= 2:
        st.write("• Welfare: Moderate welfare concerns.")
    else:
        st.write("• Welfare: Minimal welfare concerns.")

    if e >= 4:
        st.write("• Environment: High ecological impact.")
    elif e >= 2:
        st.write("• Environment: Moderate environmental footprint.")
    else:
        st.write("• Environment: Low ecological impact.")

    if h >= 4:
        st.write("• Public Health: Elevated risks (e.g. antibiotics, zoonoses).")
    elif h >= 2:
        st.write("• Public Health: Moderate health risks.")
    else:
        st.write("• Public Health: Low health risk.")

# =========================================================
# TAB 2: POLICY SIMULATOR
# =========================================================
with tab2:
    st.info("Simulate policy and scenario effects on system risk.")

    protein = st.selectbox("Protein Type ", protein_options)
    system = st.selectbox("Production System ", system_options)

    scenario = st.selectbox("Scenario", [
        "Baseline",
        "India Status Quo",
        "EU-Style Regulation",
        "High Transition Future",
        "Market-Driven Shift"
    ])

    policies = st.multiselect("Policies", [
        "Welfare Regulation",
        "Antibiotic Restrictions",
        "Environmental Regulation",
        "Plant Protein Incentives"
    ])

    base_w, base_e, base_h, base_comp, base_risk = calculate_scores(protein, system)

    w, e, h = base_w, base_e, base_h
    comp_adjustment = 0

    # POLICY EFFECTS
    for p in policies:
        if p == "Welfare Regulation":
            w -= 1.5
        elif p == "Antibiotic Restrictions":
            h -= 1.5
        elif p == "Environmental Regulation":
            e -= 1.5
        elif p == "Plant Protein Incentives":
            comp_adjustment -= 0.5

    # SCENARIO EFFECTS
    if scenario == "EU-Style Regulation":
        w -= 1.5; e -= 1.5; h -= 1.5
    elif scenario == "India Status Quo":
        e -= 0.5
    elif scenario == "High Transition Future":
        w -= 2; e -= 2; h -= 2
    elif scenario == "Market-Driven Shift":
        comp_adjustment -= 0.7

    w = max(1, min(5, w))
    e = max(1, min(5, e))
    h = max(1, min(5, h))

    comp = round((w + e + h) / 3, 2)
    comp += comp_adjustment
    comp = max(1, min(5, comp))

    if comp <= 2:
        risk = "LOW"
    elif comp <= 3:
        risk = "MODERATE"
    else:
        risk = "HIGH"

    st.subheader("📊 Before vs After")
    st.table({
        "Metric": ["Welfare","Environment","Health","Composite","Risk"],
        "Before": [base_w, base_e, base_h, base_comp, base_risk],
        "After": [w, e, h, comp, risk]
    })

    st.subheader("🧠 Strategic Insight")

    if base_risk == risk:
        st.warning("Policy mix insufficient to shift system risk.")
    elif risk == "LOW":
        st.success("System risk substantially mitigated.")
    else:
        st.write("Partial improvements; structural risks remain.")

    if st.button("Generate Policy Brief"):
        dominant = "system drivers"
        brief = generate_brief(protein, system, base_risk, risk, dominant)
        st.text_area("Policy Brief", brief, height=250)