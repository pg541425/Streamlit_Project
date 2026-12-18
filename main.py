import streamlit as st
import pandas as pd

st.title('Sales Analysis')
df = pd.read_csv('sales.csv')
st.subheader('Data Preview')
st.dataframe(df)

st.subheader('Summary')
option = st.selectbox('Select an option', ['Null Values', 'Describe'])

if option == 'Null Values':
    st.write(df.isnull().sum())
else:
    st.write(df.describe())