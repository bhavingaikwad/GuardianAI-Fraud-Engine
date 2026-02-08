import os
import pickle
import pandas as pd

print("--- 🛡️ GUARDIAN AI DIAGNOSTIC ---")
paths = {
    "Model": "models/fraud_model.pkl",
    "Sample Data": "data_sample/paysim_sample.csv",
    "Raw Data": "data/raw/paysim.csv"
}

for name, path in paths.items():
    if os.path.exists(path):
        print(f"✅ {name} found at: {path}")
    else:
        print(f"❌ {name} MISSING at: {path}")

try:
    with open(paths["Model"], 'rb') as f:
        pickle.load(f)
    print("✅ Model Artifact is loadable.")
except Exception as e:
    print(f"❌ Model Load Error: {e}")