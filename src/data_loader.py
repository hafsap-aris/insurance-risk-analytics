import os
import pandas as pd


def load_data(filepath):
    if not os.path.exists(filepath):
        print(f"ERROR: File not found at path: {os.path.abspath(filepath)}")
        return None
        
    try:
        print("Parsing file as a comma-separated dataset...")
        df = pd.read_csv(filepath, sep=',', on_bad_lines='skip', engine='c')
        print(f"Success! Data loaded seamlessly. Shape: {df.shape}")
        return df
    except Exception as e:
        print(f"Failed to load file. Error details: {e}")
        return None