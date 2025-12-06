import streamlit as st

st.set_page_config(page_title="Transport Dashboard", layout="wide")

st.title("🚦 Transport Data Dashboard")
st.write("If you see this message, Streamlit is working correctly!")

# Test Chart
import pandas as pd
import plotly.express as px

df = pd.DataFrame({
    "x": [1, 2, 3, 4],
    "y": [10, 20, 15, 30]
})

fig = px.line(df, x="x", y="y", title="Test Chart")

st.plotly_chart(fig)
