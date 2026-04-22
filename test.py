import yfinance as yf

t = yf.Ticker("TCS.NS")
print(t.history(period="1d"))