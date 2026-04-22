import streamlit as st
import pandas as pd

# --- CONFIGURATION ---
st.set_page_config(page_title="India GCC Decision Engine", page_icon="🏢", layout="wide")

# --- SCORING LOGIC & WEIGHTS ---
WEIGHTS = {
    "Talent Need": 25,
    "Cost Pressure": 20,
    "Growth Stage": 15,
    "Scalability Need": 20,
    "Strategic Intent": 20
}

def calculate_score(inputs):
    score = 0
    
    # 1. Talent Need (mapped to difficulty/demand)
    talent_map = {"Tech": 1.0, "Finance": 0.8, "Ops": 0.6, "Support": 0.5}
    score += talent_map.get(inputs['talent'], 0.5) * WEIGHTS["Talent Need"]
    
    # 2. Cost Pressure
    cost_map = {"High": 1.0, "Medium": 0.5, "Low": 0.0}
    score += cost_map.get(inputs['cost_pressure'], 0) * WEIGHTS["Cost Pressure"]
    
    # 3. Growth Stage
    growth_map = {"Scaling": 1.0, "Mature": 0.7, "Early": 0.3}
    score += growth_map.get(inputs['growth_stage'], 0) * WEIGHTS["Growth Stage"]
    
    # 4. Scalability (Hiring Challenges)
    hiring_map = {"High": 1.0, "Medium": 0.5, "Low": 0.0}
    score += hiring_map.get(inputs['hiring_challenges'], 0) * WEIGHTS["Scalability Need"]
    
    # 5. Strategic Intent (Control preference)
    control_map = {"High (In-house)": 1.0, "Low (Outsource)": 0.4}
    score += control_map.get(inputs['control_pref'], 0) * WEIGHTS["Strategic Intent"]
    
    return round(score)

def generate_recommendations(score, inputs):
    rec = {}
    
    # Core Recommendation
    if score >= 80:
        rec['decision'] = "🟢 STRONG YES"
        rec['action'] = "Immediate entry recommended."
    elif score >= 60:
        rec['decision'] = "🟡 CONDITIONAL YES"
        rec['action'] = "Evaluate carefully. Start small or use a partner."
    else:
        rec['decision'] = "🔴 WAIT / NO"
        rec['action'] = "India entry not optimal at this stage."

    # Location Logic
    if inputs['industry'] == "SaaS" or inputs['talent'] == "Tech":
        rec['location'] = "Bengaluru / Hyderabad"
        rec['loc_reason'] = "Deepest tech talent pool and mature SaaS ecosystem."
    elif inputs['industry'] == "Manufacturing":
        rec['location'] = "Chennai / Pune"
        rec['loc_reason'] = "Strong industrial corridors and manufacturing talent hubs."
    elif inputs['industry'] == "BFSI" or inputs['talent'] == "Finance":
        rec['location'] = "GIFT City / Mumbai"
        rec['loc_reason'] = "Financial capital and tax-incentivized fintech zones."
    else:
        rec['location'] = "Delhi NCR / Hyderabad"
        rec['loc_reason'] = "Excellent hubs for operations and global support."

    # Setup Model Logic
    if inputs['control_pref'] == "High (In-house)" and score >= 70:
        rec['model'] = "GCC (Captive Center)"
    elif inputs['control_pref'] == "High (In-house)" and inputs['company_size'] == "Small (<100)":
        rec['model'] = "EOR (Employer of Record) transitioning to GCC"
    elif inputs['control_pref'] == "Low (Outsource)":
        rec['model'] = "Managed Services / Pure Outsourcing"
    else:
        rec['model'] = "Hybrid (Build-Operate-Transfer)"

    # Cost Insights & Risks
    rec['savings'] = "Expected cost saving: ~40-60% compared to US/EU baselines."
    rec['risks'] = [
        "Wage inflation for top-tier niche talent.",
        "Cultural integration and time-zone management.",
        "Regulatory compliance and initial setup delays."
    ]
    
    return rec

# --- GUI LAYOUT ---
st.title("🌍 India GCC Decision Engine")
st.markdown("A research-backed framework to determine if, when, and how global companies should set up operations in India.")
st.divider()

# Input Section
st.header("1. Company Profile Inputs")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Basic Info")
    industry = st.selectbox("Industry", ["SaaS", "Manufacturing", "BFSI", "Retail", "Other"])
    company_size = st.selectbox("Company Size", ["Small (<100)", "Mid-size (100-1000)", "Enterprise (1000+)"])
    growth_stage = st.selectbox("Growth Stage", ["Early", "Scaling", "Mature"])

with col2:
    st.subheader("Business Situation")
    hiring_challenges = st.select_slider("Current Hiring Challenges", options=["Low", "Medium", "High"])
    cost_pressure = st.select_slider("Cost Reduction Pressure", options=["Low", "Medium", "High"])

with col3:
    st.subheader("Talent & Strategy")
    talent = st.selectbox("Primary Talent Need", ["Tech", "Finance", "Ops", "Support"])
    control_pref = st.radio("Control Preference", ["High (In-house)", "Low (Outsource)"])

inputs = {
    "industry": industry,
    "company_size": company_size,
    "growth_stage": growth_stage,
    "hiring_challenges": hiring_challenges,
    "cost_pressure": cost_pressure,
    "talent": talent,
    "control_pref": control_pref
}

# Action Button
st.divider()
if st.button("🚀 Generate Strategy Recommendation", type="primary", use_container_width=True):
    
    # Process Logic
    score = calculate_score(inputs)
    results = generate_recommendations(score, inputs)
    
    # Output Section
    st.header("2. Strategic Recommendation")
    
    # Score Metric
    score_col, decision_col = st.columns([1, 3])
    with score_col:
        st.metric(label="India Fit Score (Out of 100)", value=f"{score}")
    with decision_col:
        st.info(f"**Recommendation:** {results['decision']} — {results['action']}")
    
    st.divider()
    
    # Deep Dive Details
    st.subheader("Execution Playbook")
    r_col1, r_col2 = st.columns(2)
    
    with r_col1:
        st.markdown(f"**🏙️ Recommended Location:** {results['location']}")
        st.caption(f"*Why? {results['loc_reason']}*")
        st.markdown(f"**🏗️ Optimal Setup Model:** {results['model']}")
    
    with r_col2:
        st.markdown(f"**💰 Financial Outlook:** {results['savings']}")
        st.markdown("**⚠️ Top Risk Flags:**")
        for risk in results['risks']:
            st.markdown(f"- {risk}")

    # Explainability Layer
    st.divider()
    with st.expander("🧠 Explainability Layer: Why did the engine make this decision?"):
        st.write("This recommendation was generated based on the following weighted factors:")
        st.write(f"- **High weight on Talent ({WEIGHTS['Talent Need']}%):** Seeking '{talent}' talent heavily influenced the location choice.")
        st.write(f"- **Cost & Scalability ({WEIGHTS['Cost Pressure'] + WEIGHTS['Scalability Need']}%):** Your indicated pressure levels pushed the score to {score}/100.")
        st.write(f"- **Strategic Intent ({WEIGHTS['Strategic Intent']}%):** Your preference for '{control_pref}' dictated the '{results['model']}' setup model.")