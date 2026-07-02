# 🚀 Hyperliquid Trader Data & Bitcoin Sentiment Analysis

> **A Data Science portfolio project analyzing the correlation between cryptocurrency market sentiment and actual trader performance, processing over 184,000 trades to uncover actionable alpha.**

---

## 📖 About the Project

In the highly volatile world of cryptocurrency trading, understanding how market sentiment drives behavior is crucial. This project explores a fundamental question: **Do traders perform better when the market is fearful, greedy, or neutral?**

By analyzing real-world historical trading data from **Hyperliquid** (a decentralized perpetual exchange) alongside the **Bitcoin Fear/Greed Index**, this project uncovers hidden patterns in trader behavior, capital allocation, and profitability across different market cycles. The resulting insights provide data-driven trading strategies that can be used to optimize risk management and maximize returns.

### 🌟 Why This Matters (Business Impact)
- **Alpha Generation**: Identifies optimal market conditions for high-conviction trading.
- **Risk Mitigation**: Highlights specific market environments (e.g., "Neutral" chop) where trading efficiency plummets, saving capital.
- **Behavioral Finance**: Quantifies how crowd psychology (fear vs. greed) directly impacts execution sizing and win rates.

---

## 🛠️ Methodology & Technical Approach

1. **Data Ingestion & Cleaning**: Programmatically extracted, cleaned, and merged two disparate datasets using UTC timestamp alignment. Handled missing data and converted UNIX epochs to structured datetime formats.
2. **Exploratory Data Analysis (EDA)**: Conducted deep-dive statistical analysis on over 184,000 trades executed by 32 distinct large-scale traders, generating visualizations using Matplotlib and Seaborn.
3. **Advanced Sentiment Analysis**: Grouped transactional data by macroeconomic sentiment indicators to calculate localized win rates, average position sizing, and total generated PnL.

---

## 📊 The Datasets

1. **Hyperliquid Historical Trader Data**: A robust dataset containing transaction-level data (Account, Coin, Execution Price, Size, Direction, Closed PnL, etc.).
2. **Bitcoin Market Sentiment**: Daily historical records of the Bitcoin Fear & Greed Index mapping market psychology from 0 to 100.

---

## 💡 Key Insights & Findings

After processing the merged datasets, several critical patterns emerged:

- 🏆 **Extreme Greed Yields the Highest Efficiency**: Trades executed during "Extreme Greed" yielded the highest win rate (**49.01%**) and the largest average trade sizes (**$5,660**), indicating highly successful momentum trading.
- 📉 **The Danger of Neutral Markets**: Markets lacking clear directional sentiment proved to be the most challenging environment, with win rates plummeting to **31.72%**.
- 📊 **Fear Drives Volume, but lowers Efficiency**: The vast majority of trades (133k+) occurred during "Fear" conditions. While it generated massive total PnL, the win rate was much lower (**41.51%**), suggesting that traders need stricter risk management during downturns.

---

## 🚀 Tech Stack

- **Core**: Python 3
- **Data Engineering**: Pandas, PyArrow
- **Data Visualization**: Matplotlib, Seaborn
- **Environment Management**: Python venv, pip

---

## ⚙️ How to Run Locally

If you'd like to replicate the analysis or explore the data yourself, follow these steps:

### 1. Setup Environment
Clone the repository and set up a virtual environment:
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install pandas pyarrow matplotlib seaborn gdown
```

### 3. Execute the Pipeline
Run the modular pipeline scripts in sequence:

```bash
# 1. Fetch data from the cloud
python download_data.py

# 2. Clean, align, and merge the datasets
python 01_data_preprocessing.py

# 3. Generate exploratory visualizations (saved to /figures)
python 02_exploratory_data_analysis.py

# 4. Run advanced statistical analysis and export summary data
python 03_trader_sentiment_analysis.py
```

---
*Developed as part of a Data Science & Quantitative Analysis assessment.*
