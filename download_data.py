import gdown
import os

def download_file(file_id, output_path):
    print(f"Downloading to {output_path}...")
    url = f"https://drive.google.com/uc?id={file_id}"
    gdown.download(url, output_path, quiet=False)

def main():
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    
    # Historical Data
    historical_id = '1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs'
    historical_path = 'data/historical_trader_data.csv'
    
    # Fear Greed Index
    fear_greed_id = '1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf'
    fear_greed_path = 'data/fear_greed_index.csv'
    
    if not os.path.exists(historical_path):
        download_file(historical_id, historical_path)
    else:
        print(f"{historical_path} already exists. Skipping download.")
        
    if not os.path.exists(fear_greed_path):
        download_file(fear_greed_id, fear_greed_path)
    else:
        print(f"{fear_greed_path} already exists. Skipping download.")
        
    print("Download complete.")

if __name__ == "__main__":
    main()
