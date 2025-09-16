import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Choose tickers
tickers = ["AAPL", "MSFT", "GOOG"]

# Dictionary to store data
data = {}

# Fetch last 6 months of daily data for each ticker
for ticker in tickers:
    stock = yf.Ticker(ticker)
    hist = stock.history(period="2y") # daily prices for last 2 yrs
    data[ticker] = hist

# Save each stock's history into separate CSV's
for ticker, df in data.items():
    df.to_csv(f"{ticker}_history.csv")

print("Data downloaded and saved as CSV files!")

# Example: Load Apple's historical prices
df = pd.read_csv(
    "AAPL_history.csv",
    parse_dates=["Date"],   # convert "Date" column into datetime objects
    index_col="Date"        # use "Date" as the index (so you can do rolling windows)
)

print(df.head())

# Calculate daily returns (daily return = % change in closing price)
df["Daily Return"] = df["Close"].pct_change()
print(df[["Close", "Daily Return"]].head())

# Calculate volatility (volatility = standard deviation of returns)
volatility = df["Daily Return"].std()
print("Volatility:", volatility)

# Moving Averages (Trends)
df["50-day MA"] = df["Close"].rolling(window=50).mean()
df["200-day MA"] = df["Close"].rolling(window=200).mean()

# Plotting moving averages
df[["Close", "50-day MA", "200-day MA"]].plot(figsize=(12,6))
plt.title("Stock Price with Moving Averages")
plt.show()

# Export the results
df.to_csv("AAPL_analysis.csv")
print("Analytics saved to AAPL_analysis.csv")


