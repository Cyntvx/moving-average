import csv
import yfinance as yf
import statistics
import os

if not os.path.exists("eurusd.csv"):
    data = yf.download("EURUSD=X", start="2024-01-01", end="2024-12-31")
    print(data.head())
    data.to_csv("eurusd.csv", header=["Price", "High", "Low", "Open", "Volume"], index_label="Date")

try:
    prices = []
    with open("eurusd.csv") as f:
        for file in csv.DictReader(f):
            prices.append(file)
   
    def moving (prices, N):
        sliced = []
        for i, price in enumerate(prices):
            if i < N-1:
                sliced.append(None)
            else:
                window = prices[i-N+1:i+1]
                avg = statistics.mean(float(p['Price']) for p in window)
                sliced.append(avg)
        return sliced
    ma7 = moving(prices, 7)
    ma21 = moving(prices, 21)
    # print(ma7)
    # print(ma21)
    signals = []
    for i in range(len(prices)):
        if ma7[i] is  None or ma21[i] is  None:
            signals.append("Wait")
        elif ma7[i] > ma21[i]:
            signals.append("Buy")
        elif ma7[i] < ma21[i]:
            signals.append("Sell")
        print(f"Date : {prices[i]['Date']} | {prices[i]['Price']} | ma7:{ma7[i]} | ma21:{ma21[i]} | Signal:{signals[i]}")

except FileNotFoundError:
    print("File not found")

