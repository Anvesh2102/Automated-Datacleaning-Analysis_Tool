import pandas as pd
import streamlit as st

# ------------------ DATA LOADING ------------------

@st.cache_data
def load_data(file):

    na_vals = ["NA", "N/A", "null", "NULL", "-", " ", ""]

    try:
        if file.name.endswith(".csv"):
            df = pd.read_csv(
                file,
                na_values=na_vals,
                encoding="utf-8",
                low_memory=False
            )

        elif file.name.endswith(".xlsx"):
            df = pd.read_excel(
                file,
                na_values=na_vals
            )

        else:
            raise ValueError("Unsupported file format")

    except Exception:
        raise ValueError("Error reading dataset")

    # Clean column names
    df.columns = df.columns.str.strip()

    return df


# ------------------ DATA SANITIZATION ------------------

def sanitize_dataframe(df):

    df = df.copy()

    # Remove dangerous characters
    str_cols = df.select_dtypes(include="object").columns

    for col in str_cols:
        df[col] = df[col].str.replace("<", "", regex=False)
        df[col] = df[col].str.replace(">", "", regex=False)

    return df