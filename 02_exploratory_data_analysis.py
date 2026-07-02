import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_eda():
    print("Loading merged dataset...")
    df = pd.read_parquet('data/merged_trader_sentiment.parquet')
    
    os.makedirs('figures', exist_ok=True)
    
    print("Columns available:", df.columns.tolist())
    
    # Let's inspect some basic statistics
    total_trades = len(df)
    unique_traders = df['Account'].nunique()
    total_pnl = df['Closed PnL'].sum()
    print(f"Total Trades: {total_trades}")
    print(f"Unique Traders: {unique_traders}")
    print(f"Total PnL: {total_pnl}")
    
    # Map sentiment values to broader categories if needed, or just use classification
    
    # 1. PnL by Sentiment Classification
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='classification', y='Closed PnL', estimator=sum, errorbar=None)
    plt.title('Total PnL by Market Sentiment')
    plt.xlabel('Sentiment')
    plt.ylabel('Total PnL ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('figures/pnl_by_sentiment.png')
    plt.close()
    
    # 2. Average Trade Size (USD) by Sentiment
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x='classification', y='Size USD', estimator='mean')
    plt.title('Average Trade Size (USD) by Market Sentiment')
    plt.xlabel('Sentiment')
    plt.ylabel('Average Trade Size ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('figures/trade_size_by_sentiment.png')
    plt.close()
    
    # 3. Trade Frequency by Sentiment
    plt.figure(figsize=(10, 6))
    sentiment_counts = df['classification'].value_counts()
    sns.barplot(x=sentiment_counts.index, y=sentiment_counts.values)
    plt.title('Trade Frequency by Market Sentiment')
    plt.xlabel('Sentiment')
    plt.ylabel('Number of Trades')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('figures/trade_frequency_by_sentiment.png')
    plt.close()
    
    print("EDA figures generated and saved to figures/ folder.")

if __name__ == "__main__":
    run_eda()
