import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf

# Setting up plot sizes for clean charts
plt.rcParams['figure.figsize'] = (10, 5)
sns.set_style("whitegrid")

# ---------------------------------------------------------
# Step 1: Downloading Stock Data
# ---------------------------------------------------------
# Tech stocks to compare
tech_stocks = ['AAPL', 'MSFT', 'GOOGL', 'AMZN']

# Fetching 2 years of daily data
print("Fetching stock market data from Yahoo Finance...")
data = yf.download(tech_stocks, start='2022-01-01', end='2024-01-01')

# Extracting closing prices
close_prices = data['Close']

print("\nFirst 5 rows of Closing Prices:")
print(close_prices.head())

# ---------------------------------------------------------
# Step 2: Apple (AAPL) Moving Averages
# ---------------------------------------------------------
# Extracting AAPL specific data
aapl = close_prices[['AAPL']].copy()

# Calculating 20-day and 50-day moving averages
aapl['SMA_20'] = aapl['AAPL'].rolling(window=20).mean()
aapl['SMA_50'] = aapl['AAPL'].rolling(window=50).mean()

# Plotting Apple prices with moving averages
plt.figure(figsize=(12, 6))
plt.plot(aapl['AAPL'], label='AAPL Close', color='blue')
plt.plot(aapl['SMA_20'], label='20-Day SMA', color='orange')
plt.plot(aapl['SMA_50'], label='50-Day SMA', color='green')
plt.title('Apple Stock Price & Moving Averages (2022-2024)')
plt.xlabel('Date')
plt.ylabel('Price in USD ($)')
plt.legend()
plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# Step 3: Relative Strength Index (RSI) for AAPL
# ---------------------------------------------------------
# Calculating daily changes
change = aapl['AAPL'].diff()

# Separating gains and losses
gains = change.clip(lower=0)
losses = -1 * change.clip(upper=0)

# 14-day average gains and losses
avg_gain = gains.rolling(window=14).mean()
avg_loss = losses.rolling(window=14).mean()

# Calculating RS and RSI
rs = avg_gain / avg_loss
aapl['RSI'] = 100 - (100 / (1 + rs))

# Plotting RSI indicator
plt.figure(figsize=(12, 4))
plt.plot(aapl['RSI'], color='purple', label='14-Day RSI')
plt.axhline(70, color='red', linestyle='--', label='Overbought (70)')
plt.axhline(30, color='green', linestyle='--', label='Oversold (30)')
plt.title('Apple (AAPL) Relative Strength Index (RSI)')
plt.xlabel('Date')
plt.ylabel('RSI Value')
plt.legend()
plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# Step 4: Daily Returns & Correlation Analysis
# ---------------------------------------------------------
# Percentage change per day
daily_returns = close_prices.pct_change().dropna()

print("\nSummary Statistics of Daily Returns:")
print(daily_returns.describe())

# Plotting correlation heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(daily_returns.corr(), annot=True, cmap='Blues', fmt='.2f')
plt.title('Correlation Matrix of Stock Daily Returns')
plt.tight_layout()
plt.show()

# ---------------------------------------------------------
# Step 5: Risk vs. Expected Return Comparison
# ---------------------------------------------------------
# 252 trading days in a year
avg_daily_return = daily_returns.mean()
annual_return = avg_daily_return * 252

daily_volatility = daily_returns.std()
annual_volatility = daily_volatility * np.sqrt(252)

# Scatter plot for Risk vs Return
plt.figure(figsize=(8, 5))
plt.scatter(annual_volatility, annual_return, color='red', s=70)

# Labeling points
for stock in tech_stocks:
    plt.annotate(stock, 
                 (annual_volatility[stock], annual_return[stock]),
                 xytext=(8, 4), textcoords='offset points')

plt.title('Risk (Volatility) vs. Expected Annual Return')
plt.xlabel('Annualized Volatility (Risk)')
plt.ylabel('Annualized Return')
plt.tight_layout()
plt.show()