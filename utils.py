import plotly.graph_objects as go
import io
import streamlit as st

def plot_candlestick(data, sma20=None, sma50=None, sma200=None):
    fig = go.Figure(data=[go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name="Candlestick"
    )])
    if sma20 is not None:
        fig.add_trace(go.Scatter(x=data.index, y=sma20, line=dict(color="blue"), name="SMA20"))
    if sma50 is not None:
        fig.add_trace(go.Scatter(x=data.index, y=sma50, line=dict(color="orange"), name="SMA50"))
    if sma200 is not None:
        fig.add_trace(go.Scatter(x=data.index, y=sma200, line=dict(color="green"), name="SMA200"))
    return fig

def download_csv(data, filename="analysis.csv"):
    buffer = io.StringIO()
    data.to_csv(buffer, index=True)
    st.download_button(label="Download CSV", data=buffer.getvalue(), file_name=filename, mime="text/csv")
