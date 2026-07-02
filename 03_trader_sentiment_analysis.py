import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def run_advanced_analysis():
    print("Loading merged dataset...")
    df = pd.read_parquet('data/merged_trader_sentiment.parquet')
    
    # Win rate by sentiment
    df['is_win'] = df['Closed PnL'] > 0
    
    plt.figure(figsize=(10, 6))
    win_rate = df.groupby('classification')['is_win'].mean() * 100
    sns.barplot(x=win_rate.index, y=win_rate.values)
    plt.title('Win Rate (%) by Market Sentiment')
    plt.xlabel('Sentiment')
    plt.ylabel('Win Rate (%)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('figures/win_rate_by_sentiment.png')
    plt.close()
    
    # Performance of Longs vs Shorts in different sentiments
    if 'Side' in df.columns or 'Direction' in df.columns:
        dir_col = 'Side' if 'Side' in df.columns else 'Direction'
        # Some platforms use 'B' and 'S' or 'Long'/'Short'
        print(f"Using {dir_col} for direction. Unique values: {df[dir_col].unique()}")
        
        plt.figure(figsize=(12, 6))
        sns.barplot(data=df, x='classification', y='Closed PnL', hue=dir_col, estimator=sum, errorbar=None)
        plt.title(f'Total PnL by Sentiment and Trade Direction')
        plt.xlabel('Sentiment')
        plt.ylabel('Total PnL ($)')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('figures/pnl_by_sentiment_and_direction.png')
        plt.close()
        
    # Analyze Top Traders
    # Find top 10 traders by total PnL
    top_traders = df.groupby('Account')['Closed PnL'].sum().nlargest(10).index
    df_top = df[df['Account'].isin(top_traders)]
    
    plt.figure(figsize=(12, 6))
    sns.barplot(data=df_top, x='classification', y='Closed PnL', estimator=sum, errorbar=None)
    plt.title('Total PnL of Top 10 Traders by Market Sentiment')
    plt.xlabel('Sentiment')
    plt.ylabel('Total PnL ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('figures/top_traders_pnl_by_sentiment.png')
    plt.close()
    
    print("Advanced analysis figures generated and saved to figures/ folder.")
    
    # Save a summary statistics table for the report
    summary = df.groupby('classification').agg(
        total_trades=('Trade ID', 'count'),
        total_pnl=('Closed PnL', 'sum'),
        avg_trade_size=('Size USD', 'mean'),
        win_rate=('is_win', 'mean')
    ).reset_index()
    summary['win_rate'] = (summary['win_rate'] * 100).round(2)
    summary.to_csv('data/sentiment_summary_stats.csv', index=False)
    print("Summary stats saved to data/sentiment_summary_stats.csv")

if __name__ == "__main__":
    run_advanced_analysis()
