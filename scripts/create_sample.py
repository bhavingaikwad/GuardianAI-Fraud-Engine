import pandas as pd
import os

def generate_samples():
    # Ensure the directory exists
    os.makedirs('data_sample', exist_ok=True)
    
    raw_path = 'data/raw/paysim.csv'
    
    if os.path.exists(raw_path):
        print("🔍 Found raw dataset. Extracting forensic sample...")
        # Load only 1,000 rows for the demo/dashboard
        df_sample = pd.read_csv(raw_path, nrows=1000)
        df_sample.to_csv('data_sample/paysim_sample.csv', index=False)
        print("✅ Success: Created data_sample/paysim_sample.csv")
    else:
        print(f"❌ Error: Could not find {raw_path}")

if __name__ == "__main__":
    generate_samples()