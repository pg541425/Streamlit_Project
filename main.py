import streamlit as st
import pandas as pd

st.title('Sales Analysis')
df = pd.read_csv('sales.csv')
st.subheader('Data Preview')
st.dataframe(df)

st.subheader('Summary')
st.write(df.describe())