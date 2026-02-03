import yfinance as yf
import pandas as pd
import numpy as np
import os

# --- 1. SET THE PATH TO YOUR CURRENT FOLDER ---
# This line finds exactly where your 'run_alpha.py' is sitting
current_folder = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_folder)
print(f"🚀 Working in folder: {current_folder}")

# --- 2. CONFIGURATION & DATA ---
assets = ['AAPL', 'JNJ', 'XOM', 'BTC-USD', 'GLD']
weights = np.array([0.2, 0.2, 0.2, 0.2, 0.2])

print(f"📥 Downloading market data...")
raw_data = yf.download(assets, start="2023-01-01", end="2025-01-01")
prices = raw_data['Adj Close'] if 'Adj Close' in raw_data.columns else raw_data['Close']
prices = prices.ffill().dropna()

# --- 3. MATH ENGINE ---
returns = prices.pct_change().dropna()
cov_matrix = returns.cov()
port_volatility = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
mean_return = returns.mean().dot(weights)

# Monte Carlo Simulation
sim_rets = np.random.normal(mean_return, port_volatility, (252, 10000))
final_results = 10000 * (1 + sim_rets).cumprod(axis=0)[-1]

# --- 4. SAVING DIRECTLY TO THE PROJECT FOLDER ---
prices.to_csv("1_portfolio_prices.csv")
returns.to_csv("2_portfolio_returns.csv")
returns.corr().to_csv("3_portfolio_correlations.csv")
pd.DataFrame(final_results, columns=['FinalValue']).to_csv("4_monte_carlo_results.csv")

print("\n✅ SUCCESS!")
print(f"Check your 'AlphaPulse_Project' folder now. You should see 4 new CSV files.")