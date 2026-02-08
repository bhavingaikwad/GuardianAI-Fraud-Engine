import pandas as pd

def find_top_suspects(data_path):
    df = pd.read_csv(data_path)
    
    # Identify accounts with highest centrality (Hubs)
    top_mules = df[['nameDest', 'dest_pagerank', 'amount']].sort_values(
        by='dest_pagerank', ascending=False
    ).drop_duplicates('nameDest').head(10)
    
    print("\n🕵️‍♂️ TOP 10 SUSPECTED MONEY MULE HUBS:")
    print(top_mules)
    return top_mules

if __name__ == "__main__":
    # Run this on your processed graph data
    find_top_suspects('data/processed/paysim_with_graph.csv')