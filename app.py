import streamlit as st
from core.data_loader import load_data

st.set_page_config(page_title="Data Cleaning Tool", layout="wide")
st.title("Automated Data Cleaning Tool")

uploaded_file = st.file_uploader("Upload CSV or Excel file")

if uploaded_file:
    df = load_data(uploaded_file)

    st.subheader("Raw Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")
    st.write(df.describe(include="all"))
