import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import google.generativeai as genai

# ----------------------
# API KEYS
# ----------------------
ALPHA_VANTAGE_KEY = "8BC6FWXVOTDUXFC8"   # replace with your Alpha Vantage key
GOOGLE_AI_KEY = "AIzaSyCMvfeuE5usfJMDk8Fri_V7YoZLrhjf7w4"
genai.configure(api_key=GOOGLE_AI_KEY)


# ----------------------
# Fetch Data Functions
# ----------------------
def fetch_intraday(symbol, interval="5min"):
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "TIME_SERIES_INTRADAY",
        "symbol": symbol,
        "interval": interval,
        "apikey": ALPHA_VANTAGE_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()
    if "Time Series (5min)" not in data:
        return None
    df = pd.DataFrame.from_dict(data["Time Series (5min)"], orient="index")
    df = df.rename(columns={
        "1. open": "Open",
        "2. high": "High",
        "3. low": "Low",
        "4. close": "Close",
        "5. volume": "Volume"
    })
    df.index = pd.to_datetime(df.index)
    return df.astype(float).sort_index()


def fetch_daily(symbol):
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": ALPHA_VANTAGE_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()
    if "Time Series (Daily)" not in data:
        return None
    df = pd.DataFrame.from_dict(data["Time Series (Daily)"], orient="index")
    df = df.rename(columns={
        "1. open": "Open",
        "2. high": "High",
        "3. low": "Low",
        "4. close": "Close",
        "5. volume": "Volume"
    })
    df.index = pd.to_datetime(df.index)
    return df.astype(float).sort_index()


def fetch_weekly(symbol):
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "TIME_SERIES_WEEKLY",
        "symbol": symbol,
        "apikey": ALPHA_VANTAGE_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()
    if "Weekly Time Series" not in data:
        return None
    df = pd.DataFrame.from_dict(data["Weekly Time Series"], orient="index")
    df = df.rename(columns={
        "1. open": "Open",
        "2. high": "High",
        "3. low": "Low",
        "4. close": "Close",
        "5. volume": "Volume"
    })
    df.index = pd.to_datetime(df.index)
    return df.astype(float).sort_index()


# ----------------------
# Phase 3 - AI Predictions
# ----------------------
def ai_predict(symbol, df):
    if df is None or df.empty:
        return "No data available for AI prediction."
    last_close = df["Close"].iloc[-1]
    prompt = f"""
    You are an expert financial AI. Analyze {symbol}.
    The last close price was {last_close}.
    Suggest whether to BUY, HOLD, or SELL with reasoning.
    """
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"AI Prediction Error: {e}"


# ----------------------
# Phase 4 - Advanced Analysis
# ----------------------
def plot_candlestick(df, symbol):
    fig = go.Figure(data=[go.Candlestick(
        x=df.index,
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        name=symbol
    )])
    fig.update_layout(title=f"{symbol} Candlestick Chart", xaxis_rangeslider_visible=False)
    return fig


def add_moving_average(df, window=20):
    df[f"MA{window}"] = df["Close"].rolling(window=window).mean()
    return df


# ----------------------
# Streamlit UI
# ----------------------
st.set_page_config(page_title="Stock Analyzer Pro", layout="wide")
st.title("📈 Stock Analyzer Pro (All Phases - Alpha Vantage)")

symbol = st.text_input("Enter Stock Symbol", "AAPL")

if st.button("Analyze"):
    # Phase 1: Intraday
    st.subheader("🔹 Phase 1: Intraday (5 min)")
    intraday = fetch_intraday(symbol)
    if intraday is not None:
        st.line_chart(intraday["Close"])
        st.write(intraday.tail())
    else:
        st.error("No intraday data found (API limit may be exceeded).")

    # Phase 2: Daily
    st.subheader("🔹 Phase 2: Daily Data")
    daily = fetch_daily(symbol)
    if daily is not None:
        st.line_chart(daily["Close"])
        st.write(daily.tail())
    else:
        st.error("No daily data found.")

    # Phase 2: Weekly
    st.subheader("🔹 Phase 2: Weekly Data")
    weekly = fetch_weekly(symbol)
    if weekly is not None:
        st.line_chart(weekly["Close"])
        st.write(weekly.tail())
    else:
        st.error("No weekly data found.")

    # Phase 3: AI Predictions
    st.subheader("🔹 Phase 3: AI Stock Prediction")
    ai_text = ai_predict(symbol, daily)
    st.success(ai_text)

    # Phase 4: Advanced Analysis
    st.subheader("🔹 Phase 4: Advanced Analysis (Candlestick + MA20)")
    if daily is not None:
        daily = add_moving_average(daily, 20)
        fig = plot_candlestick(daily, symbol)
        st.plotly_chart(fig, use_container_width=True)
        st.line_chart(daily[["Close", "MA20"]])
    else:
        st.error("No data for advanced analysis.")
