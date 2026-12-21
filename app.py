import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from prophet import Prophet

st.set_page_config(page_title="Precious Metals Forecasting", layout="wide")
st.title("Gold, Silver & Platinum Price Forecasting")

USD_TO_INR = 83

st.sidebar.header("Settings")
metal = st.sidebar.selectbox("Select Metal", ["Gold", "Silver", "Platinum"])

@st.cache_data
def load_and_forecast(metal):
    file_map = {
        "Gold": "gold_features.csv",
        "Silver": "silver_features.csv",
        "Platinum": "platinum_features.csv"
    }
    df = pd.read_csv(file_map[metal])
    df['Date'] = pd.to_datetime(df['Date'])
    
    prophet_df = df[['Date', 'Close']].copy()
    prophet_df.columns = ['ds', 'y']
    
    model = Prophet(yearly_seasonality=True, weekly_seasonality=True)
    model.fit(prophet_df)
    
    future = model.make_future_dataframe(periods=180)
    forecast = model.predict(future)
    forecast['yhat_inr'] = forecast['yhat'] * USD_TO_INR
    return df, forecast

df, forecast = load_and_forecast(metal)

min_date = df['Date'].min().date()
max_hist = df['Date'].max().date()
max_future = forecast['ds'].max().date()

st.sidebar.subheader("Select Dates for Comparison")
old_date = st.sidebar.date_input("Old Date (Historical)", value=max_hist, min_value=min_date, max_value=max_hist)
future_date = st.sidebar.date_input("Future Date", value=max_future, min_value=max_hist, max_value=max_future)

def get_historical_price(date):
    row = df[df['Date'].dt.date == date]
    return row['Close'].values[0] * USD_TO_INR if not row.empty else None

def get_future_price(date):
    row = forecast[forecast['ds'].dt.date == date]
    return row['yhat_inr'].values[0] if not row.empty else None

old_price = get_historical_price(old_date)
fut_price = get_future_price(future_date)

# Chart
fig = go.Figure()
fig.add_trace(go.Scatter(x=df['Date'], y=df['Close']*USD_TO_INR, mode='lines', name='Historical', line=dict(color='blue')))
future_forecast = forecast[forecast['ds'] > df['Date'].max()]
fig.add_trace(go.Scatter(x=future_forecast['ds'], y=future_forecast['yhat_inr'], mode='lines', name='Forecast', line=dict(color='orange', dash='dash')))
fig.update_layout(title=f"{metal} Price Forecast (INR)", xaxis_title="Date", yaxis_title="Price (₹)")
st.plotly_chart(fig, use_container_width=True)

# Comparison
st.subheader("Price Comparison")

if old_price and fut_price:
    change = fut_price - old_price
    change_pct = (change / old_price) * 100
    
    if change > 0:
        arrow = "▲"
        color = "green"
    else:
        arrow = "▼"
        color = "red"
    
    # Proper table
    comparison_data = {
        "Old Date": [str(old_date)],
        "Old Price (₹)": [f"₹{old_price:,.2f}"],
        "% Change": [f"{arrow} {abs(change_pct):.2f}%"],
        "Future Date": [str(future_date)],
        "Future Price (₹)": [f"{arrow} ₹{fut_price:,.2f}"]
    }
    comparison_df = pd.DataFrame(comparison_data)
    st.dataframe(comparison_df, use_container_width=True, hide_index=True)
    
    # Colored text below
    st.markdown(f"""
    <div style='text-align:center; font-size:16px; margin-top:10px;'>
        <b>Old Date:</b> {old_date} | <b>Old Price:</b> ₹{old_price:,.2f} &nbsp;|&nbsp;
        <b style='color:{color};'>% Change: {arrow} {abs(change_pct):.2f}%</b> &nbsp;|&nbsp;
        <b>Future Date:</b> {future_date} | <b style='color:{color};'>Future Price: {arrow} ₹{fut_price:,.2f}</b>
    </div>
    """, unsafe_allow_html=True)
else:
    st.warning("Could not find prices for the selected dates. Try different dates.")