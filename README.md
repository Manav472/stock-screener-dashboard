# Stock Screener and Dashboard

A mini-project that fetches historical stock data, computes analytics (returns, moving averages, volatility), and visualizes insights in **Excel**.  
Inspired by Bloomberg-style dashboards, this project demonstrates **data fetching, analytics, and visualization skills**.

---

## 📌 Features
- Fetches historical stock data using `yfinance` (Python).
- Calculates:
  - Daily Returns
  - 50-day Moving Average
  - 200-day Moving Average
  - Volatility (std. dev. of returns)
- Identifies **Golden Cross** (bullish) and **Death Cross** (bearish) signals.
- Exports analysis results to `.csv` for visualization.
- Charts built in Excel showing Price vs Moving Averages and return distributions.

---

## 🛠️ Tech Stack
- **Python** → Data fetching & analytics  
  - Libraries: `yfinance`, `pandas`, `matplotlib` (optional quick plots)  
- **Excel** → Visualization & dashboards  

---

## 📂 Project Structure

STOCK SCREENER AND DASHBOARD
│── README.md               # Project documentation
│
├── src/                    # Python code
│   └── stock_fetcher.py
│
├── data/                   # CSV outputs
│   ├── AAPL_history.csv
│   ├── AAPL_analysis.csv
│   ├── MSFT_history.csv
│   └── GOOG_history.csv
│
├── visuals/                # Charts & images
│   ├── excel_line_chart.png
│   ├── excel_line_chart_with_cross.png
│   └── excel_bar_chart_returns.png

---

# 📦 Getting Started

1. **Clone the repo:**
   ```bash
   git clone https://github.com/Manav472/stock-screener-dashboard.git
   ```
2. **Install dependencies** 
   ```bash
   pip install yfinance pandas matplotlib
   ```
3. **Fetch stock data**  
   ```bash
   python src/stock_fetcher.py
   ```
4. **Analyse data**
   - The script generates *_history.csv and *_analysis.csv files under data/.
   - These contain daily price history and moving average calculations.
5. **Visualise**
   - Open files in Excel 
   - Create line charts (Close vs 50-day vs 200-day MA).
   - Highlight Golden Cross / Death Cross points.
   - Use bar charts for daily returns distribution.


---  

# 📊 Example Visualizations
- Price vs Moving Averages with Golden/Death Cross
- Daily Returns Distribution

---

# 🎯 Why This Project?
This project simulates a mini Bloomberg Terminal dashboard:
 - Demonstrates ability to work with real-world financial data.
 - Combines Python analytics with business-facing visualization tools.
 - Great portfolio piece for finance, data, or tech internships.

---

# 🔮 Future Improvements
- Add support for multiple tickers with one combined dashboard.
- Include advanced indicators (RSI, MACD, Bollinger Bands).
- Deploy as a simple web app (Streamlit or Flask).

---

# 👨‍💻 Author: Manav
# 📅 Year: 2025