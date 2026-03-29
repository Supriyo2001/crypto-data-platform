import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
import plotly.express as px

# Load env
load_dotenv()

# DB connection
def get_engine():
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    db = os.getenv("DB_NAME")

    return create_engine(f"postgresql://{user}:{password}@{host}:{port}/{db}")

# Load data
@st.cache_data
def load_data():
    engine = get_engine()
    query = "SELECT * FROM crypto_prices"
    df = pd.read_sql(query, engine)
    return df

# App UI
st.set_page_config(page_title="Crypto Dashboard", layout="wide")

st.title("🚀 Crypto Market Dashboard")

df = load_data()

# Sidebar filter
coins = st.sidebar.multiselect(
    "Select Coins",
    options=df["name"].unique(),
    default=df["name"].unique()[:10]
)

filtered_df = df[df["name"].isin(coins)]

# --- METRICS ---
col1, col2, col3 = st.columns(3)

col1.metric("Total Coins", len(filtered_df))
col2.metric("Avg Price", f"${filtered_df['price'].mean():.2f}")
col3.metric("Total Market Cap", f"${filtered_df['market_cap'].sum():,.0f}")

# --- CHARTS ---

st.subheader("💰 Price by Coin")
fig_price = px.bar(filtered_df, x="name", y="price", color="name")
st.plotly_chart(fig_price, use_container_width=True)

st.subheader("📈 Market Cap")
fig_market = px.pie(filtered_df, names="name", values="market_cap")
st.plotly_chart(fig_market, use_container_width=True)

st.subheader("🔥 Price Change (24h)")
fig_change = px.bar(filtered_df, x="name", y="price_change_24h", color="name")
st.plotly_chart(fig_change, use_container_width=True)

st.subheader("📊 Volume Analysis")
fig_volume = px.bar(filtered_df, x="name", y="volume", color="name")
st.plotly_chart(fig_volume, use_container_width=True)

# Raw data
st.subheader("📄 Raw Data")
st.dataframe(filtered_df)
