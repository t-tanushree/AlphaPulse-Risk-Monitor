# AlphaPulse: Quantitative Portfolio Risk Monitor 📈

An end-to-end financial risk analytics tool that automates data acquisition, performs statistical risk modeling, and visualizes portfolio health.

## 🚀 Overview
AlphaPulse is designed for modern portfolio management. It calculates the mathematical relationship between diverse assets (Equities, Crypto, and Gold) and uses Monte Carlo simulations to predict potential future losses.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Libraries:** `yfinance` (Data), `pandas` (ETL), `numpy` (Linear Algebra/Matrix Covariance)
- **Visualization:** Tableau Public
- **Financial Models:** Monte Carlo Simulation, Value at Risk (VaR), Correlation Matrices

## 📊 Key Features
- **Automated Pipeline:** Fetches 2 years of real-market data for AAPL, JNJ, XOM, BTC-USD, and GLD.
- **Risk Math:** Computes a 5x5 Correlation Matrix to detect "hidden" risks between assets.
- **Predictive Modeling:** Runs **10,000 Monte Carlo iterations** to determine the 95% Value at Risk (VaR).
- **Interactive Dashboard:** A Tableau interface featuring a Risk Heatmap, Price Trends, and a Forecast Histogram.

## 📁 Project Structure
- `run_alpha.py`: The Python engine for data and math.
- `AlphaPulse_Dashboard.twbx`: The interactive Tableau dashboard file.
- `data/`: Sample CSV exports of correlations and simulation results.

## 💡 Insights
Through this project, I identified that while Bitcoin (BTC) adds high volatility, its low correlation with Gold (GLD) provides significant diversification benefits for a $10,000 model portfolio.
