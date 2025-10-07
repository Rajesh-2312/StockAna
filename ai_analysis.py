import google.generativeai as genai

GOOGLE_API_KEY = "AIzaSyCMvfeuE5usfJMDk8Fri_V7YoZLrhjf7w4"
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

def ai_stock_analysis(ticker, latest_close, rsi, sma20, sma50, sma200, trend):
    prompt = f"""
    Stock {ticker} analysis:
    Latest Close: {latest_close}
    RSI: {rsi}, SMA20: {sma20}, SMA50: {sma50}, SMA200: {sma200}
    Trend: {trend}
    Suggest:
    1. Intraday strategy (buy/sell/hold)
    2. Delivery strategy (buy/sell/hold)
    3. Key risks
    """
    response = model.generate_content(prompt)
    return response.text
