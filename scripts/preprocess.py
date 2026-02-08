import pandas as pd
import networkx as nx

def run_pipeline(input_path, output_path):
    df = pd.read_csv(input_path)
    print(f"Ingesting {len(df)} transactions...")
    
    # PageRank Logic
    G = nx.from_pandas_edgelist(df, source='nameOrig', target='nameDest', create_using=nx.DiGraph())
    pagerank = nx.pagerank(G, alpha=0.85)
    
    df['orig_pagerank'] = df['nameOrig'].map(pagerank)
    df['dest_pagerank'] = df['nameDest'].map(pagerank)
    
    df.to_csv(output_path, index=False)
    print(f"✅ Processed data saved to {output_path}")

if __name__ == "__main__":
    run_pipeline('data/raw/paysim.csv', 'data/processed/paysim_with_graph.csv')