import os
import datetime
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt
import seaborn as sns

#Create folder for saving plots
if not os.path.exists("plots"):
    os.makedirs("plots")

#Date range for data
start = datetime.datetime(2025, 1, 1)
end = datetime.datetime(2025, 11, 25)

#Fetch data from Yahoo Finance
def fetch_data(ticker):
    df = yf.download(ticker, start=start, end=end, auto_adjust=False)
    return df

#Calculate moving averages
def moving_average(data, window_size):
    return data['Close'].rolling(window=window_size).mean()

# Plot single stock with moving averages
def plot_stock_data(data, ticker):
    plt.figure(figsize=(14, 7))
    plt.plot(data['Close'], label='Closing Price', color='blue')
    plt.plot(moving_average(data, 50), label='50-Day MA', color='red')
    plt.plot(moving_average(data, 200), label='200-Day MA', color='green')
    plt.title(f'{ticker} Stock Price with Moving Averages')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend()
    plt.grid(True)
    
    # Save the plot
    plt.savefig(os.path.join("plots", f"{ticker}_stock_plot.png"))
    
    # Show the plot
    plt.show()
    plt.close()

#Compare multiple stocks in a box plot
def compare_stocks_boxplot(tickers):
    all_data = pd.DataFrame()
    for ticker in tickers:
        data = fetch_data(ticker)
        all_data[ticker] = data['Close']
    
    plt.figure(figsize=(14, 7))
    sns.boxplot(data=all_data)
    plt.title('Stock Price Comparison')
    plt.xlabel('Ticker')
    plt.ylabel('Closing Price')
    plt.grid(True)
    
    # Save the box plot
    plt.savefig(os.path.join("plots", "stocks_boxplot.png"))
    
    # Show the plot
    plt.show()
    plt.close()

#Main function
if __name__ == "__main__":
    tickers = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'NVDA', 'META', 'NFLX', 'INTC', 'AMD', 'IBM']
    
    # Plot individual stock charts
    for ticker in tickers:
        stock_data = fetch_data(ticker)
        plot_stock_data(stock_data, ticker)

    

 
    # Plot comparison boxplot
    compare_stocks_boxplot(tickers)
