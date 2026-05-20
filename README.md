# ETF Momentum Strategy Backtest

## Overview
Backtested a momentum-based ETF investment strategy across 8 major ETFs from 2018 to 2024 using Python.

## Strategy
Each month, rank 8 ETFs by 3-month returns and invest equally in the top 3. Rebalance monthly.

## ETFs Tested
SPY, QQQ, IWM, XLF, XLK, XLE, GLD, TLT

## Results
- Sharpe Ratio: 0.96
- Annualized Volatility: 17.61%
- Max Drawdown: -19.34%
- Beta vs SPY: 0.75
- Strategy outperformed SPY benchmark across the full period

## Tools
Python, pandas, yfinance, matplotlib, numpy