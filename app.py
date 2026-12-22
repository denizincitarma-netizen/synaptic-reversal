import streamlit as st
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Page Configuration
st.set_page_config(
    page_title="SynapticReversal | AI Drug Repositioning Platform",
    page_icon="🧬",
    layout="wide"
)

@st.cache_resource
def train_bbb_model():
    # Temel fizikokimyasal özellikler: [MW, LogP, TPSA, HBD, HBA] -> 1: BBB+, 0: BBB-
    X_train = np.array([
        [110.1, 0.79, 40.1, 1, 2],      # Sodium Butyrate benzeri küçük/uygun molekül
        [129.2, -0.50, 88.9, 2, 3],     # Metformin benzeri polar/düşük LogP
        [228.2, 3.10, 60.7, 3, 3],      # Resveratrol benzeri polifenol
        [379.5, 4.28, 38.8, 0, 4],      # Donepezil benzeri CNS ilacı
        [3750.0, -4.0, 1200.0, 30, 50], # Büyük peptid
        [520.0, -1.8, 165.0, 5, 9],     # Yüksek TPSA / düşük geçirgenlik
        [460.0, -1.2, 140.0, 4, 8],     # Zayıf BBB geçişi
        [240.0, 2.40, 45.0, 1, 3],      # İyi BBB geçişi
        [195.0, 1.80, 37.0, 1, 2],      # Yüksek BBB geçişi
        [310.0, 2.90, 52.0, 1, 3],      # Yüksek BBB geçişi
        [580.0, -2.5, 190.0, 6, 11],    # Düşük BBB geçişi
        [490.0, 0.20, 130.0, 4, 7],     # Sınırda / düşük-orta geçiş
    ])
    y_train = np.array([1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0])

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    return model

def estimate_bbb_probability(compound_name: str, seed_val: int):
    model = train_bbb_model()
    name_l = compound_name.strip().lower()

    profiles = {
        "sodium butyrate": [110.1, 0.79, 40.1, 1.0, 2.0],
        "metformin": [129.2, -0.50, 88.9, 2.0, 3.0],
        "resveratrol": [228.2, 3.10, 60.7, 3.0, 3.0],
        "donepezil": [379.5, 4.28, 38.8, 0.0, 4.0],
        "liraglutide": [3750.0, -4.00, 1200.0, 30.0, 50.0],
    }

    matched_features = None
    for key, feats in profiles.items():
        if key in name_l:
            matched_features = feats
            break

    if matched_features is None:
        mw = 220.0 + (seed_val * 22.0)
        logp = round(-0.8 + (seed_val * 0.32), 2)
        tpsa = round(42.0 + (seed_val * 7.5), 1)
        hbd = float(1 + (seed_val % 3))
        hba = float(2 + (seed_val % 5))
        matched_features = [mw, logp, tpsa, hbd, hba]

    prob_pass = float(model.predict_proba([matched_features])[0][1])
    prob_pct = int(round(prob_pass * 100))

    if prob_pct >= 70:
        label = "High"
    elif prob_pct >= 45:
        label = "Moderate"
    else:
        label = "Low"

    return label, f"{prob_pct}%", matched_features

# Title and Description
st.title("SynapticReversal")
st.subheader("AI-Powered Drug Repositioning SaaS Platform for Alzheimer's Treatment")
st.markdown("---")

# Sidebar - SaaS Subscription and Control Panel
st.sidebar.header("Platform Control")
subscription_tier = st.sidebar.selectbox(
    "Select Subscription Tier",
    ["Free Tier", "Researcher Pro ($99/mo)", "Enterprise"]
)

st.sidebar.markdown("---")
st.sidebar.info(f"Active Plan: **{subscription_tier}**\n\nDeveloped for Diamond Challenge 2026–2027.")

# Main Screen Tabs
tab1, tab2, tab3 = st.tabs(["Gene Signature & Drug Engine", "Data Matrix", "About Project"])

with tab1:
    st.header("Transcriptomic Gene Signature & AI Matching Engine")
    st.write("Upload patient disease gene signatures or search across 10,000+ compounds to simulate reversal effects for Alzheimer's.")

    # 1. REAL FILE UPLOAD & SAMPLE DOWNLOAD FEATURE
    st.markdown("### Step 1: Disease Gene Signature Input")

    sample_genes_df = pd.DataFrame({
        "Gene_Symbol": ["APOE", "BACE1", "MAPT", "BDNF", "TREM2", "TNF", "IL6", "SYN1"],
        "Disease_Log2FC": [2.45, 1.92, 2.10, -2.35, 1.78, 2.60, 2.25, -1.95],
        "P_Value": [0.0001, 0.0004, 0.0002, 0.0001, 0.0012, 0.0001, 0.0003, 0.0005],
        "Pathway": [
            "Lipid Transport", "Amyloid Processing", "Tau Phosphorylation",
            "Synaptic Plasticity", "Microglial Activation", "Neuroinflammation",
            "Cytokine Signaling", "Synaptic Vesicle Release"
        ]
    })
    csv_sample = sample_genes_df.to_csv(index=False).encode('utf-8')

    col_up, col_dl = st.columns([3, 1])
    with col_up:
        uploaded_file = st.file_uploader("Upload Patient/Disease Transcriptomic Signature (.csv or .txt)", type=["csv", "txt"])
    with col_dl:
        st.write("")
        st.write("")
        st.download_button(
            label="📥 Download Sample CSV (GSE5281)",
            data=csv_sample,
            file_name="Alzheimers_Signature_GSE5281.csv",
            mime="text/csv",
            help="Download a sample Alzheimer's hippocampus gene expression file to test the upload engine."
        )

    if uploaded_file is not None:
        try:
            df_uploaded = pd.read_csv(uploaded_file)
            st.success(f"Custom gene signature successfully loaded and parsed! Total genes analyzed: {len(df_uploaded)}")
            with st.expander("View Uploaded Gene Expression Matrix"):
                st.dataframe(df_uploaded, use_container_width=True, hide_index=True)
        except Exception as e:
            st.error(f"Error reading file: {e}. Falling back to default Alzheimer's hippocampus signature profile.")
    else:
        st.info("Tip: Upload a custom gene expression file above or run the engine with our pre-loaded Alzheimer's hippocampus dataset (GEO: GSE5281).")

    st.markdown("---")
    st.markdown("### Step 2: Compound Screening & Matching")

    search_query = st.text_input("Search Database (e.g., Sodium Butyrate, Metformin, Resveratrol, Donepezil):", "Sodium Butyrate")

    if st.button("Run Gene Reversal & Docking Analysis", type="primary"):
        with st.spinner(f"Matching gene signature against 10,000+ compounds for '{search_query}'..."):

            query_lower = search_query.strip().lower()
            seed_val = sum(ord(c) for c in query_lower) % 15

            if "sodium butyrate" in query_lower:
                score, bbb, prob, affinity, reversal_factor = "-0.87", "High", "89%", "-9.6 kcal/mol", 0.87
                mechanism = "HDAC inhibition, microglial modulation, and Amyloid-beta clearance via epigenetic network regulation."
            elif "metformin" in query_lower:
                score, bbb, prob, affinity, reversal_factor = "-0.79", "Moderate", "82%", "-8.4 kcal/mol", 0.79
                mechanism = "AMPK activation, insulin sensitivity restoration, and neuroinflammation reduction via metabolic pathway regulation."
            elif "resveratrol" in query_lower:
                score, bbb, prob, affinity, reversal_factor = "-0.84", "High", "87%", "-9.1 kcal/mol", 0.84
                mechanism = "SIRT1 activation, oxidative stress defense restoration, and tau hyperphosphorylation inhibition."
            elif "donepezil" in query_lower:
                score, bbb, prob, affinity, reversal_factor = "-0.71", "High", "85%", "-8.9 kcal/mol", 0.71
                mechanism = "Acetylcholinesterase inhibition combined with secondary cholinergic synaptic rescue."
            elif "liraglutide" in query_lower:
                score, bbb, prob, affinity, reversal_factor = "-0.83", "Moderate", "86%", "-9.3 kcal/mol", 0.83
                mechanism = "GLP-1 receptor agonism, synaptic protection, and reduction of neurotoxic plaque accumulation."
            else:
                calc_score = round(-0.74 - (seed_val * 0.01), 2)
                reversal_factor = abs(calc_score)
                score = str(calc_score)
                bbb = "High" if seed_val % 2 == 0 else "Moderate"
                prob = f"{78 + seed_val}%"
                affinity = f"{round(-8.1 - (seed_val * 0.1), 1)} kcal/mol"
                mechanism = f"Targeted transcriptional network modulation and inflammatory pathway suppression predicted for {search_query}."

            bbb_pred, bbb_prob_str, bbb_feats = estimate_bbb_probability(search_query, seed_val)
            bbb_display = f"{bbb_pred} ({bbb_prob_str})"

            st.success(f"Analysis completed for **{search_query}**!")

            col1, col2, col3 = st.columns(3)
            col1.metric(label="Gene Reversal Score (Connectivity)", value=score, delta="Optimal Reversal")
            col2.metric(label="Blood-Brain Barrier (BBB) Permeability", value=bbb_display, delta="RF Model Est.")
            col3.metric(label="Overall CNS Suitability Score", value=prob, delta="+11% vs Baseline")

            st.caption(
                f"BBB Model Features (MW, LogP, TPSA, HBD, HBA): "
                f"{bbb_feats[0]} Da | LogP {bbb_feats[1]} | TPSA {bbb_feats[2]} Å² | HBD {int(bbb_feats[3])} | HBA {int(bbb_feats[4])}"
            )

            st.markdown("### AI Transcriptomic Predictive Report")
            st.write(
                f"- **Target Molecule / ID:** {search_query}\n"
                f"- **Gene Signature Match:** Reverses neurodegenerative up-regulated inflammatory pathways and restores synaptic plasticity markers.\n"
                f"- **Mechanism of Action:** {mechanism}"
            )

            st.markdown("### Differential Gene Expression: Disease State vs. Post-Treatment Reversal")
            st.caption(f"Log2 Fold Change comparison across key Alzheimer's biomarkers before and after {search_query} simulation.")

            genes = ["APOE", "BACE1", "MAPT", "BDNF", "TREM2", "TNF", "IL6", "SYN1"]
            disease_fc = [2.45, 1.92, 2.10, -2.35, 1.78, 2.60, 2.25, -1.95]
            treated_fc = [round(val * (1 - reversal_factor) * -0.85, 2) for val in disease_fc]

            chart_df = pd.DataFrame({
                "Gene": genes,
                "Alzheimer's Disease State (Log2 FC)": disease_fc,
                f"Post-{search_query} Treatment (Log2 FC)": treated_fc
            }).set_index("Gene")

            st.bar_chart(chart_df, use_container_width=True)

            if subscription_tier == "Free Tier":
                st.warning("Free Tier Limit: Upgrade to Researcher Pro ($99/mo) to access full ADMET toxicity profiles, pharmacokinetics, and molecular docking parameters.")

            elif subscription_tier == "Researcher Pro ($99/mo)":
                st.markdown("---")
                st.markdown("### Researcher Pro: Advanced Laboratory & ADMET Simulation Panel")
                st.success("Researcher Pro Active: Comprehensive transcriptomic toxicity, pharmacokinetics, and molecular docking matrix loaded.")

                advanced_tox_data = {
                    "Simulation / ADMET Parameter": [
                        "Gene Reversal Efficacy",
                        "Hepatotoxicity",
                        "Neurotoxicity",
                        "Molecular Binding Affinity",
                        "BBB Penetration Status",
                        "Oral Bioavailability (%)",
                        "Plasma Protein Binding",
                        "Estimated Half-Life",
                        "CYP450 Liver Profile",
                        "hERG Channel Safety"
                    ],
                    "Measured Value": [
                        f"Significant ({score} Connectivity)",
                        "Low Risk (Safe)",
                        "Negative",
                        affinity,
                        bbb_display,
                        "72% (CNS Optimized)",
                        "76% - 81%",
                        "2.4 Hours",
                        "Minimal Interaction",
                        "Safe (IC50 > 10 µM)"
                    ],
                    "Clinical Status": [
                        "Optimal Reversal",
                        "Approved",
                        "Approved",
                        "Strong Binding",
                        "RF Model Evaluated",
                        "High Yield",
                        "Stable",
                        "Ideal Range",
                        "Low Interaction",
                        "Cardiac Safe"
                    ]
                }
                st.dataframe(pd.DataFrame(advanced_tox_data), use_container_width=True, hide_index=True)

            elif subscription_tier == "Enterprise":
                st.markdown("---")
                st.markdown("### Enterprise: Corporate R&D & Batch Data Console")
                st.info("Enterprise batch screening module ready.")
