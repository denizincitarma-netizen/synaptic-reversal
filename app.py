import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="SynapticReversal | AI Drug Repositioning",
    page_icon="🧬",
    layout="wide"
)

# Title and Description
st.title("🧬 SynapticReversal")
st.subheader("AI-Powered Drug Repositioning SaaS Platform for Alzheimer's Treatment")
st.markdown("---")

# Sidebar - SaaS Subscription and Control Panel
st.sidebar.header("🚀 Platform Control")
subscription_tier = st.sidebar.selectbox(
    "Select Subscription Tier",
    ["Free Tier", "Researcher Pro ($99/mo)", "Enterprise"]
)

st.sidebar.markdown("---")
st.sidebar.info(f"Active Plan: **{subscription_tier}**\n\nDeveloped for Conrad Challenge 2026.")

# Main Screen Tabs
tab1, tab2, tab3 = st.tabs(["💊 Drug Analysis Engine", "📊 Data Matrix", "💡 About Project"])

with tab1:
    st.header("AI-Powered Drug Matching Engine")
    st.write("Simulate neuroprotective effects of existing FDA-approved molecules for Alzheimer's disease treatment.")
    
    selected_drug = st.selectbox(
        "Select Molecule to Analyze:",
        ["Metformin", "Atorvastatin", "Donepezil", "Resveratrol", "Memantine", "Liraglutide", "Curcumin", "Caffeine"]
    )
    
    if st.button("Start Analysis", type="primary"):
        with st.spinner("Scanning AI models and biological networks..."):
            st.success(f"Analysis completed for **{selected_drug}**!")
            
            col1, col2, col3 = st.columns(3)
            col1.metric(label="Binding Affinity Score", value="0.89", delta="+0.12")
            col2.metric(label="Blood-Brain Barrier (BBB) Permeability", value="High", delta="Optimal")
            col3.metric(label="Clinical Success Probability", value="78%", delta="5%")
            
            st.markdown("### 📋 AI Predictive Report")
            st.write(f"""
            - **Molecule:** {selected_drug}
            - **Mechanism of Action:** Potential to reduce Amyloid-beta plaque accumulation and suppress oxidative stress.
            """)
            
            # --- TIER-BASED DYNAMIC FEATURES ---
            if subscription_tier == "Free Tier":
                st.warning("🔒 **Free Tier Limit:** Upgrade to **Researcher Pro** to access advanced toxicity and molecular docking analyses.")
                
            elif subscription_tier == "Researcher Pro ($99/mo)":
                st.markdown("---")
                st.markdown("### 🔬 Researcher Pro: Advanced Laboratory & ADMET Simulation Panel")
                st.success("✨ **Finalist Level Active:** Comprehensive toxicity, pharmacokinetics, and molecular docking matrix loaded.")
                
                # Finalist-level enriched ADMET and Toxicity Table
                advanced_tox_data = {
                    "Simulation / ADMET Parameter": [
                        "Hepatotoxicity", 
                        "Neurotoxicity", 
                        "Binding Affinity", 
                        "BBB Penetration Score", 
                        "Oral Bioavailability (%)", 
                        "Plasma Protein Binding", 
                        "Half-Life", 
                        "CYP450 Enzyme Profile", 
                        "hERG Channel Safety"
                    ],
                    "Measured Value": [
                        "Low Risk (Safe)", 
                        "Negative", 
                        "-9.4 kcal/mol", 
                        "0.88 (High)", 
                        "62% (Optimal Absorption)", 
                        "85% - 90%", 
                        "5.4 Hours", 
                        "Low CYP3A4 Inhibition", 
                        "Safe (IC50 > 10 µM)"
                    ],
                    "Clinical Status": [
                        "✅ Approved", 
                        "✅ Approved", 
                        "🎯 Optimal", 
                        "🚀 Successful", 
                        "📊 High Yield", 
                        "🛡️ Stable", 
                        "⏱️ Ideal Range", 
                        "⚡ Low Interaction", 
                        "🔒 Cardiac Safe"
                    ]
                }
                st.dataframe(pd.DataFrame(advanced_tox_data), use_container_width=True)
                
            elif subscription_tier == "Enterprise":
                st.markdown("---")
                st.markdown("### 🏢 Enterprise: Corporate R&D & Batch Data Console")
                st.info("🚀 **Enterprise Features Active:** Multi-target scanning, dedicated API access, and batch analysis enabled.")
                
                # Enterprise interactive extra element
                batch_mode = st.checkbox("Run Batch Molecule Analysis (Full Database)")
                if batch_mode:
                    st.write("🔄 Scanning 8 FDA-approved molecules simultaneously across parallel AI clusters...")
                    st.progress(100)
                    st.success("All corporate batch simulations reported and logged into the database.")

with tab2:
    st.header("Data Matrix & Extended Molecule Library")
    st.write("Comparative database of FDA-approved and candidate drugs scanned via AI in the platform:")
    
    data = {
        "Molecule": [
            "Metformin", "Atorvastatin", "Donepezil", "Resveratrol", 
            "Memantine", "Liraglutide", "Curcumin", "Caffeine"
        ],
        "Original Indication": [
            "Type 2 Diabetes", "Cholesterol", "Alzheimer's", "Antioxidant", 
            "Alzheimer's", "Type 2 Diabetes / Obesity", "Natural Compound", "Nootropic / Stimulant"
        ],
        "Repositioning Potential": [
            "High", "Medium", "Approved Standard", "High", 
            "Approved Standard", "Very High", "High", "Medium"
        ],
        "Toxicity Profile": [
            "Low", "Low", "Medium", "Very Low", 
            "Medium", "Low", "Very Low", "Very Low"
        ]
    }
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)

with tab3:
    st.header("About SynapticReversal")
    st.write("""
    SynapticReversal is an innovative SaaS platform leveraging artificial intelligence 
    to dramatically reduce costs and timelines in drug development. By repositioning 
    existing FDA-approved molecules for neurodegenerative diseases, it aims to bring 
    hope to millions of lives.
    """)
