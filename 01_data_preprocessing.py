import pandas as pd
import numpy as np

def load_and_preprocess():
    print("Loading datasets...")
    # Load fear greed
    df_fg = pd.read_csv('data/fear_greed_index.csv')
    df_fg['date'] = pd.to_datetime(df_fg['date'])
    # Keep only date and value/classification
    df_fg = df_fg[['date', 'value', 'classification']]
    
    # Load historical trader data
    # Some columns might have mixed types, let's load carefully
    print("Loading trader data (this may take a moment)...")
    df_trader = pd.read_csv('data/historical_trader_data.csv')
    
    # The 'Timestamp' in trader data appears to be in milliseconds (1.73e12)
    # Convert it to datetime
    df_trader['datetime'] = pd.to_datetime(df_trader['Timestamp'], unit='ms')
    df_trader['date'] = df_trader['datetime'].dt.floor('D') # floor to day for joining
    
    # Clean PnL (fill nan with 0 for open trades if they don't have PnL)
    df_trader['Closed PnL'] = df_trader['Closed PnL'].fillna(0)
    
    print("Merging datasets on Date...")
    # Merge datasets on the date column
    df_merged = pd.merge(df_trader, df_fg, on='date', how='inner')
    
    # Save the processed data for next steps
    print(f"Merged dataset shape: {df_merged.shape}")
    df_merged.to_parquet('data/merged_trader_sentiment.parquet', index=False)
    print("Saved processed data to data/merged_trader_sentiment.parquet")

if __name__ == "__main__":
    load_and_preprocess()
