from pocketflow import Flow
import json
import yfinance as yf
import requests

class StockFlow(Flow):
    
    def load_stocks(self):
        with open("stocks.json") as f:
            data = json.load(f)
        return data["stocks"]

    def fetch_prices(self, stocks):
        prices = {}

        for stock in stocks:
            try:
                ticker = yf.Ticker(f"{stock}.NS")
                data = ticker.history(period="1d")

                if data.empty:
                    prices[stock] = "No Data"
                    continue

                price = data["Close"].iloc[-1]
                prices[stock] = round(price, 2)

            except Exception:
                prices[stock] = "Error"

        return prices

    def format_message(self, prices):
        msg = "📊 Stock Prices:\n\n"
        for k, v in prices.items():
            msg += f"{k}: {v}\n"
        return msg

    def run_flow(self):
        stocks = self.load_stocks()
        prices = self.fetch_prices(stocks)
        message = self.format_message(prices)
        return message