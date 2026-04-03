import pandas as pd
import requests
import io
import os

FAKE_CSV_URL = "https://raw.githubusercontent.com/SushwanthReddy/Fake-News-Detection-using-Machine-Learning/master/data/Fake.csv"
TRUE_CSV_URL = "https://raw.githubusercontent.com/SushwanthReddy/Fake-News-Detection-using-Machine-Learning/master/data/True.csv"
OUTPUT_FILE = "dataset_full.csv"

def download_csv(url):
    print(f"Downloading from {url}...")
    response = requests.get(url)
    response.raise_for_status()
    return pd.read_csv(io.StringIO(response.content.decode('utf-8')))

def main():
    try:
        # Download datasets
        print("Downloading Fake news data...")
        fake_df = download_csv(FAKE_CSV_URL)
        fake_df['label'] = 'FAKE'
        
        print("Downloading True news data...")
        true_df = download_csv(TRUE_CSV_URL)
        true_df['label'] = 'REAL'
        
        # Merge datasets
        print("Merging datasets...")
        full_df = pd.concat([fake_df, true_df], ignore_index=True)
        
        # Shuffle dataset
        full_df = full_df.sample(frac=1, random_state=42).reset_index(drop=True)
        
        # Save to file
        print(f"Saving merged dataset with {len(full_df)} records to {OUTPUT_FILE}...")
        full_df.to_csv(OUTPUT_FILE, index=False)
        print("Success!")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
