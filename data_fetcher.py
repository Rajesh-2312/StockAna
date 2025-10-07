import pandas as pd
import streamlit as st
import requests

ALPHA_VANTAGE_KEY = "8BC6FWXVOTDUXFC8"

def fetch_stock_data(ticker, period="1y"):
    """Fetch daily stock data using Alpha Vantage"""
    try:
        url = f"https://www.alphavantage.co/query"
        params = {
            "function": "TIME_SERIES_DAILY_ADJUSTED",
            "symbol": ticker,
            "outputsize": "full",
            "apikey": ALPHA_VANTAGE_KEY
        }
        r = requests.get(url, params=params)
        data = r.json()

        if "Time Series (Daily)" not in data:
            st.error(f"No data found for {ticker}")
            return pd.DataFrame()

        df = pd.DataFrame.from_dict(data["Time Series (Daily)"], orient="index", dtype=float)
        df.index = pd.to_datetime(df.index)
        df = df.rename(columns={
            "1. open": "Open",
            "2. high": "High",
            "3. low": "Low",
            "4. close": "Close",
            "5. adjusted close": "Adj Close",
            "6. volume": "Volume"
        })
        df = df.sort_index()

        # trim based on period
        if period == "1y":
            df = df.last("365D")
        elif period == "6mo":
            df = df.last("180D")
        elif period == "3mo":
            df = df.last("90D")

        return df
    except Exception as e:
        st.error(f"Error fetching data for {ticker}: {str(e)}")
        return pd.DataFrame()


def fetch_intraday_data(ticker, interval="5m"):
    """Fetch intraday stock data using Alpha Vantage"""
    try:
        url = f"https://www.alphavantage.co/query"
        params = {
            "function": "TIME_SERIES_INTRADAY",
            "symbol": ticker,
            "interval": interval,
            "outputsize": "compact",
            "apikey": ALPHA_VANTAGE_KEY
        }
        r = requests.get(url, params=params)
        data = r.json()

        key = f"Time Series ({interval})"
        if key not in data:
            st.warning(f"No intraday data available for {ticker}")
            return pd.DataFrame()

        df = pd.DataFrame.from_dict(data[key], orient="index", dtype=float)
        df.index = pd.to_datetime(df.index)
        df = df.rename(columns={
            "1. open": "Open",
            "2. high": "High",
            "3. low": "Low",
            "4. close": "Close",
            "5. volume": "Volume"
        })
        df = df.sort_index()

        return df
    except Exception as e:
        st.error(f"Error fetching intraday data for {ticker}: {str(e)}")
        return pd.DataFrame()


def fetch_intraday_safe(ticker):
    """Safe intraday data fetching with fallback"""
    intraday = fetch_intraday_data(ticker, interval="5min")
    if not intraday.empty:
        return intraday
    else:
        st.warning(f"Intraday data not available for {ticker}. Using daily instead.")
        return fetch_stock_data(ticker, period="5d")
