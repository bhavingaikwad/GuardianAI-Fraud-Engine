import streamlit as st
import pandas as pd
import pickle
import os

st.set_page_config(
    page_title="GuardianAI | Forensic Engine",
    page_icon="🛡️",
    layout="wide"
)

@st.cache_resource
def load_assets():
    """
    Load serialized XGBoost model from the artifacts directory.
    """
    model_path = 'models/fraud_model.pkl'
    if not os.path.exists(model_path):
        model_path = 'fraud_model.pkl' # Cloud fallback
        
    if os.path.exists(model_path):
        with open(model_path, 'rb') as f:
            return pickle.load(f)
    return None

def get_mule_stats(file_path):
    """
    Perform topological audit to identify high-centrality hubs.
    """
    try:
        data = pd.read_csv(file_path)
        if 'dest_pagerank' in data.columns:
            return data[['nameDest', 'dest_pagerank', 'amount']].sort_values(
                by='dest_pagerank', ascending=False
            ).drop_duplicates('nameDest').head(10)
    except FileNotFoundError:
        pass
    return None

# --- Application Logic ---
clf = load_assets()

st.title("🛡️ GuardianAI: Financial Crime Scanner")
st.caption("Advanced Transaction Monitoring via Gradient Boosting & Graph Topology")
st.divider()

# Sidebar: Investigation Parameters
with st.sidebar:
    st.header("Forensic Input")
    amt = st.number_input("Transaction Amount ($)", min_value=0.0, value=10000.0)
    tx_type = st.selectbox("Protocol", ["TRANSFER", "CASH_OUT", "PAYMENT", "DEBIT"])
    
    st.subheader("Origin Context")
    s_old = st.number_input("Sender Initial Balance", value=50000.0)
    s_new = st.number_input("Sender Final Balance", value=40000.0)
    
    st.subheader("Destination Context")
    r_old = st.number_input("Receiver Initial Balance", value=0.0)
    r_new = st.number_input("Receiver Final Balance", value=10000.0)

# Main Dashboard Execution
if st.button("Execute Risk Analysis", type="primary"):
    if clf:
        # Feature Mapping (Matches Training Pipeline 03)
        type_enc = 0 if tx_type == "TRANSFER" else 1
        
        # Topological Inference Simulation
        p_rank = 0.0003 if tx_type == "TRANSFER" else 0.00001
        
        features = ['amount', 'oldbalanceOrg', 'newbalanceOrig', 
                    'oldbalanceDest', 'newbalanceDest', 'type_encoded',
                    'orig_pagerank', 'dest_pagerank']
        
        obs = pd.DataFrame([[amt, s_old, s_new, r_old, r_new, type_enc, p_rank, p_rank]], 
                           columns=features)
        
        prob = clf.predict_proba(obs)[0][1]
        is_fraud = prob > 0.5
        
        res1, res2, res3 = st.columns(3)
        res1.metric("System Verdict", "🚨 FLAG" if is_fraud else "✅ CLEAR")
        res2.metric("Risk Probability", f"{prob:.2%}")
        res3.metric("PageRank Index", f"{p_rank:.5f}")
        
        if is_fraud:
            st.error("Confidence threshold exceeded. Potential Money Laundering pattern detected.")
        else:
            st.success("Risk threshold within acceptable limits.")
    else:
        st.warning("Model artifact not detected in /models.")

# Investigative Leaderboard Logic
st.divider()
st.subheader("🕵️‍♂️ Topological Hub Audit (Smurfing Detection)")

# Robust pathing: Try local processed data first, then the sample folder
# Updated path logic inside app.py
audit_paths = [
    'data/processed/paysim_with_graph.csv', # Works on Mac
    'data_sample/paysim_sample.csv',        # Works in Docker
    '/app/data_sample/paysim_sample.csv'    # Absolute Docker path fallback
]

hubs = None
for path in audit_paths:
    if os.path.exists(path):
        hubs = get_mule_stats(path)
        if hubs is not None:
            break

if hubs is not None:
    hubs.columns = ['Account ID', 'PageRank Score', 'Total Volume ($)']
    st.dataframe(hubs, use_container_width=True, hide_index=True)
else:
    st.error("Forensic data source not found. Run 'scripts/create_sample.py' to generate the audit fuel.")