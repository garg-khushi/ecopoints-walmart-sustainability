# Save as dashboard.py
import streamlit as st
import requests
st.title("Supply Chain AI Optimizer Demo")
product = st.selectbox("Select a product:", ['Product_A', 'Product_B', 'Product_C'])
periods = st.slider("Forecast days:", 1, 14, 7)
if st.button("Get Forecast"):
res = requests.post("http://localhost:8000/forecast", json={"product": product, "peri
if res.ok:
data = res.json()
df = pd.DataFrame(data['forecast'])
st.write(df)
45: API Development
Build a REST API to serve forecasts using FastAPI.
56: Frontend/Dashboard Setup
Build a simple dashboard with Streamlit to visualize forecasts.
st.line_chart(df.set_index('ds')['yhat'])
else:
st.error("Error fetching forecast.")