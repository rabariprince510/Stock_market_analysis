# 📈 Stock Market Analysis & Visualization

A Python-based stock market analysis project that retrieves historical stock data from **Yahoo Finance** and performs technical and statistical analysis on selected technology companies.

The project analyzes **Apple (AAPL), Microsoft (MSFT), Alphabet (GOOGL), and Amazon (AMZN)** using stock prices, moving averages, RSI, daily returns, correlation, volatility, and annualized returns.

---

## 📌 Project Overview

This project demonstrates how Python can be used to collect, analyze, and visualize real-world financial market data.

The project performs the following major analyses:

* 📊 Historical stock price analysis
* 📈 20-day and 50-day Simple Moving Averages (SMA)
* 📉 Relative Strength Index (RSI)
* 🔗 Stock daily-return correlation analysis
* ⚠️ Risk and volatility analysis
* 💰 Expected annual return comparison
* 📊 Data visualization using charts and graphs

The stock data is downloaded directly from **Yahoo Finance** using the `yfinance` library.

---

## 🏢 Stocks Analyzed

The project compares four major technology companies:

| Company           | Stock Symbol |
| ----------------- | ------------ |
| Apple             | AAPL         |
| Microsoft         | MSFT         |
| Alphabet (Google) | GOOGL        |
| Amazon            | AMZN         |

The program downloads historical daily data from **January 1, 2022 to January 1, 2024**.

---

## 🛠️ Technologies Used

* **Python**
* **Pandas** – Data manipulation and analysis
* **NumPy** – Numerical calculations
* **Matplotlib** – Data visualization
* **Seaborn** – Statistical visualization
* **yfinance** – Downloading stock-market data from Yahoo Finance

The required libraries are imported at the beginning of the project.

---

## 📂 Project Structure

```text
Stock-Market-Analysis/
│
├── first(3).py
└── README.md
```

---

## ⚙️ Installation

### 1. Install Python

Make sure Python is installed on your computer.

Check your Python version:

```bash
python --version
```

### 2. Install Required Libraries

Run:

```bash
pip install pandas numpy matplotlib seaborn yfinance
```

---

## ▶️ How to Run the Project

Clone or download the project and open the project directory.

Run:

```bash
python "first(3).py"
```

The program will download stock-market data and display the analysis results and visualizations.

---

# 🔍 Features & Analysis

## 1. 📥 Stock Data Collection

The project downloads historical stock-market data for AAPL, MSFT, GOOGL, and AMZN using Yahoo Finance.

```python
tech_stocks = ['AAPL', 'MSFT', 'GOOGL', 'AMZN']

data = yf.download(
    tech_stocks,
    start='2022-01-01',
    end='2024-01-01'
)
```

The closing prices are then extracted for further analysis.

---

## 2. 📈 Moving Average Analysis

The project calculates:

* **20-Day Simple Moving Average**
* **50-Day Simple Moving Average**

for Apple (AAPL).

```python
aapl['SMA_20'] = aapl['AAPL'].rolling(window=20).mean()
aapl['SMA_50'] = aapl['AAPL'].rolling(window=50).mean()
```

These moving averages are plotted together with Apple's closing price to visualize price trends.

---

## 3. 📊 Relative Strength Index (RSI)

The project calculates the **14-day RSI** for Apple.

RSI is a momentum indicator commonly used to identify potentially overbought or oversold market conditions.

The project calculates daily price changes, separates gains and losses, calculates average gains/losses, and then calculates RSI.

The chart includes:

* **70 level** → Overbought reference
* **30 level** → Oversold reference

---

## 4. 🔗 Daily Returns & Correlation

The project calculates the daily percentage returns of all four stocks:

```python
daily_returns = close_prices.pct_change().dropna()
```

It then generates summary statistics using:

```python
daily_returns.describe()
```

A correlation heatmap is also created to visualize how the daily returns of the stocks relate to each other.

---

## 5. ⚠️ Risk vs. Expected Return

The project calculates annualized return and annualized volatility.

It assumes **252 trading days per year**.

### Annualized Return

```text
Annual Return = Average Daily Return × 252
```

### Annualized Volatility

```text
Annual Volatility = Daily Volatility × √252
```

The calculations are implemented using NumPy and Pandas.

Finally, a scatter plot compares:

* **Risk → Annualized Volatility**
* **Return → Annualized Return**

Each stock is labeled on the chart.

---

# 📊 Expected Outputs

When the program runs, it produces:

### 1. Closing Price Output

The first five rows of the downloaded closing-price data are displayed.

### 2. Apple Moving Average Chart

Shows:

* AAPL closing price
* 20-day SMA
* 50-day SMA

### 3. Apple RSI Chart

Shows:

* 14-day RSI
* 70 overbought reference
* 30 oversold reference

### 4. Correlation Heatmap

Displays the correlation between the daily returns of:

* AAPL
* MSFT
* GOOGL
* AMZN

### 5. Risk vs Return Scatter Plot

Compares the annualized risk and return of all four stocks.

---

# 📚 Concepts Demonstrated

This project demonstrates practical applications of:

* Python programming
* Pandas DataFrames
* NumPy calculations
* Financial data analysis
* Time-series analysis
* Moving averages
* Technical indicators
* RSI calculation
* Percentage returns
* Correlation analysis
* Volatility calculation
* Data visualization
* Statistical analysis

---

# ⚠️ Disclaimer

This project is created for **educational and analytical purposes only**.

The calculations and visualizations should **not be considered financial advice or investment recommendations**. Past stock performance does not guarantee future results.

---

# 🚀 Future Improvements

Possible improvements include:

* Add more companies and sectors
* Add interactive charts
* Add candlestick charts
* Add additional technical indicators such as MACD and Bollinger Bands
* Allow users to enter custom stock symbols
* Allow users to select custom date ranges
* Add portfolio performance analysis
* Add automated report generation
* Build a Streamlit dashboard
* Add stock-price prediction models using machine learning

---

# 👨‍💻 Author

**Prince Rabari**

A Python-based data analysis project focused on understanding stock-market data through visualization and statistical analysis.

---

## ⭐ If You Like This Project

If you found this project useful for learning Python, Pandas, financial analysis, or data visualization, consider giving the repository a ⭐ on GitHub.

# Screenshots of the project is given below:
<img width="1202" height="644" alt="Screenshot (109)" src="https://github.com/user-attachments/assets/3809a7f7-0f59-4700-a483-5474bf86745c" />
<img width="1196" height="448" alt="Screenshot (110)" src="https://github.com/user-attachments/assets/d167616c-9227-4efa-b1ec-b96ce7232b7a" />
<img width="792" height="644" alt="Screenshot (111)" src="https://github.com/user-attachments/assets/e792c48d-1515-4e21-8443-cb5391f586fa" />
<img width="793" height="547" alt="Screenshot (112)" src="https://github.com/user-attachments/assets/194b53ad-ad76-4f2c-8e2e-b2d30358b869" />
<img width="649" height="435" alt="Screenshot (113)" src="https://github.com/user-attachments/assets/4d83bdd4-9941-4753-bc03-d067d70ae90a" />

# Video explaining the project is given below:



https://github.com/user-attachments/assets/db6d77f4-03f3-4d6b-86ff-41e388016909









