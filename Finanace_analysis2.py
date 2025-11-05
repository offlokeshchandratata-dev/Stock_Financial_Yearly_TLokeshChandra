import os
import datetime
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import seaborn as sns
from openpyxl.workbook import Workbook
import cufflinks as cf
from plotly.offline import init_notebook_mode, plot
import plotly.io as pio

# Ensure Plotly opens charts in browser (best for VS Code)
pio.renderers.default = 'browser'

# Enable offline plotting and integrate cufflinks with pandas
init_notebook_mode(connected=True)
cf.go_offline()

# Create folder for saving plots
if not os.path.exists("plots2"):
    os.makedirs("plots2")

# Date range for data
start = datetime.datetime(2025, 1, 1)
end = datetime.datetime(2025, 11, 25)

# Download data for each bank
tickers = ['BAC', 'C', 'WFC', 'JPM', 'GS', 'MS']
bac = yf.download('BAC', start=start, end=end)
c = yf.download('C', start=start, end=end)
wfc = yf.download('WFC', start=start, end=end)
jpm = yf.download('JPM', start=start, end=end)
gs = yf.download('GS', start=start, end=end)
ms = yf.download('MS', start=start, end=end)

# Combine all banks into a single dataframe
bank_stocks = pd.concat([bac, c, wfc, jpm, gs, ms], axis=1, keys=tickers)
print(bank_stocks.head())

# Save combined data
bank_stocks.to_excel("bank_stocks_data.xlsx")
bank_stocks.to_csv("bank_stocks_data.csv")

# === EDA ===
print("MAX closing price for each stock:")
print(bank_stocks.xs('Close', level=1, axis=1).max())

print("\nMIN closing price for each stock:")
print(bank_stocks.xs('Close', level=1, axis=1).min())

print("\nAVERAGE closing price for each stock:")
print(bank_stocks.xs('Close', level=1, axis=1).mean())

# Calculate daily returns
returns = pd.DataFrame()
for tick in tickers:
    returns[tick + ' Return'] = bank_stocks[tick]['Close'].pct_change()

print("\nSample Returns Data:")
print(returns.head())

# Pairplot for returns
sns.pairplot(returns[1:])
plt.savefig(os.path.join("plots2", "bank_stocks_pairplot.png"))
plt.show()

# Correlation heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(returns.corr(), annot=True, cmap='coolwarm')
plt.title('Bank Stocks Return Correlation Heatmap')
plt.savefig(os.path.join("plots2", "bank_stocks_correlation_heatmap.png"))
plt.show()

# Best and worst day returns
print("\nBest and Worst Day Returns for Each Bank Stock:")
print("Worst days:\n", returns.idxmin())
print("\nBest days:\n", returns.idxmax())

# Plot daily returns
for tick in tickers:
    plt.figure(figsize=(14, 7))
    plt.plot(returns[tick + ' Return'], label=f'{tick} Daily Return')
    plt.title(f'{tick} Stock Daily Returns')
    plt.xlabel('Date')
    plt.ylabel('Daily Return')
    plt.legend()
    plt.grid(True)
    plt.savefig(os.path.join("plots2", f"{tick}_daily_return.png"))
    plt.show()
    plt.close()