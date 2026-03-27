import streamlit as st
import requests
import pandas as pd

st.title("RSI Overbought vs Oversold Ratio")

api_key = st.text_input("Enter Alpha Vantage API Key", type="password")
symbol = st.text_input("Enter Stock Symbol (e.g., RELIANCE.BSE or RELIANCE.NS)")

if st.button("Calculate"):
    if not api_key or not symbol:
        st.warning("Please enter API key and symbol")
    else:
        url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&outputsize=full&apikey={api_key}"
        r = requests.get(url)
        data = r.json()

        if "Time Series (Daily)" not in data:
            st.error("Invalid symbol or API issue")
        else:
            df = pd.DataFrame.from_dict(data["Time Series (Daily)"], orient="index")
            df = df.astype(float)
            df = df.sort_index()

            close = df["4. close"]

            # RSI Calculation (14)
            delta = close.diff()
            gain = (delta.where(delta > 0, 0)).rolling(14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(14).mean()

            rs = gain / loss
            rsi = 100 - (100 / (1 + rs))

            overbought = (rsi > 70).sum()
            oversold = (rsi < 30).sum()

            if oversold == 0:
                ratio = "No oversold days"
            else:
                ratio = round(overbought / oversold, 2)

            st.success(f"Overbought days: {overbought}")
            st.success(f"Oversold days: {oversold}")
            st.success(f"Ratio (OB/OS): {ratio}")