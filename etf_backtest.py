import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

tickers = ["SPY","QQQ","IWM","XLF","XLK","XLE","GLD","TLT"]
data = yf.download(tickers, start="2018-01-01", end="2024-01-01")["Close"]

monthly = data.resample("ME").last()
returns = monthly.pct_change()
momentum = monthly.pct_change(3)

portfolio_returns = []
for i in range(3, len(momentum)):
    top3 = momentum.iloc[i-1].nlargest(3).index
    period_return = returns.iloc[i][top3].mean()
    portfolio_returns.append(period_return)

portfolio = pd.Series(portfolio_returns)
spy_returns = returns["SPY"].iloc[3:].reset_index(drop=True)

sharpe = (portfolio.mean() / portfolio.std()) * np.sqrt(12)
volatility = portfolio.std() * np.sqrt(12)
cumulative = (1 + portfolio).cumprod()
drawdown = (cumulative / cumulative.cummax() - 1).min()
beta = portfolio.cov(spy_returns) / spy_returns.var()

print(f"Sharpe Ratio: {sharpe:.2f}")
print(f"Annualized Volatility: {volatility:.2%}")
print(f"Max Drawdown: {drawdown:.2%}")
print(f"Beta vs SPY: {beta:.2f}")

cumulative.plot(label="ETF Momentum Strategy")
(1 + spy_returns).cumprod().plot(label="SPY Benchmark")
plt.legend()
plt.title("ETF Momentum Strategy vs SPY")
plt.savefig("backtest_results.png")
plt.close()

print(f"Sharpe Ratio: {sharpe:.2f}")
print(f"Annualized Volatility: {volatility:.2%}")
print(f"Max Drawdown: {drawdown:.2%}")
print(f"Beta vs SPY: {beta:.2f}")
