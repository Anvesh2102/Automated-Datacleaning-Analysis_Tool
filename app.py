import streamlit as st
import io
import pandas as pd

# ------------------ IMPORT CORE & ANALYSIS MODULES ------------------

from core.data_loader import load_data
from core.cleaning_pipeline import clean_dataset, quality_metrics

from analysis.dataset_detector import detect_dataset_type
from analysis.employee_analysis import employee_summary, top_10_paid, payroll_list
from analysis.student_analysis import marks_summary, top_students
from analysis.generic_analysis import (
    generic_overview,
    numeric_analysis,
    categorical_analysis
)
from analysis.data_quality import data_quality_summary
from analysis.data_quality_score import compute_quality_score

# ------------------ PAGE CONFIG ------------------

st.set_page_config(page_title="Automated Data Cleaning Tool", layout="wide")
st.title("🧠 Automated Data Cleaning & Analysis Tool")

# ------------------ FILE UPLOAD ------------------

uploaded_file = st.file_uploader("📁 Upload CSV or Excel file")

if uploaded_file:

    df = load_data(uploaded_file)
    raw_df = df.copy()

    # ------------------ DATA QUALITY BASELINE ------------------

    quality = data_quality_summary(df)
    quality_score = compute_quality_score(
        df,
        quality["Missing Percentage (%)"],
        quality["Duplicate Rows"]
    )

    dataset_type = detect_dataset_type(df)

    # ------------------ CREATE TABS ------------------

    tab1, tab2, tab3, tab4 = st.tabs([
        "📁 Data Preview",
        "🧹 Cleaning",
        "📊 Analysis",
        "📈 Dashboard"
    ])

    # ================== TAB 1: DATA PREVIEW ==================

    with tab1:
        st.subheader("📁 Dataset Information")

        st.write({
            "Rows": df.shape[0],
            "Columns": df.shape[1],
            "Column Names": list(df.columns),
            "Numeric Columns": list(df.select_dtypes(include="number").columns),
            "Categorical Columns": list(df.select_dtypes(exclude="number").columns)
        })

        st.subheader("🔍 Dataset Preview")
        st.dataframe(df.head(20))


    # ================== TAB 2: CLEANING ==================

    with tab2:
        st.subheader("🧹 Dataset Cleaning")

        if st.button("Clean Dataset"):
            cleaned_df = clean_dataset(df)

            before = quality_metrics(raw_df)
            after = quality_metrics(cleaned_df)

            comparison_df = pd.DataFrame({
                "Metric": before.keys(),
                "Before Cleaning": before.values(),
                "After Cleaning": after.values()
            })

            st.subheader("🔍 Before vs After Comparison")
            st.dataframe(comparison_df)

            st.subheader("🧼 Cleaned Dataset Preview")
            st.dataframe(cleaned_df.head(20))

            # Download cleaned dataset
            buffer = io.StringIO()
            cleaned_df.to_csv(buffer, index=False)

            st.download_button(
                label="⬇️ Download Cleaned Dataset",
                data=buffer.getvalue(),
                file_name="cleaned_dataset.csv",
                mime="text/csv"
            )

    # ================== TAB 3: ANALYSIS ==================

    with tab3:
        st.subheader("📊 Data Quality Overview")
        st.json(quality)

        st.metric("📈 Data Quality Score", f"{quality_score} / 100")

    # ================== TAB 4: DASHBOARD ==================

    with tab4:
        st.subheader(f"Detected Dataset Type: {dataset_type.upper()}")

        # -------- EMPLOYEE DASHBOARD --------
        if dataset_type == "employee":
            summary = employee_summary(df)
            st.json(summary)

            st.subheader("💰 Payroll List")
            st.dataframe(payroll_list(df))

            st.subheader("🏆 Top 10 Highest Paid Employees")
            st.dataframe(top_10_paid(df))

        # -------- STUDENT DASHBOARD --------
        elif dataset_type == "student":
            summary = marks_summary(df)
            st.json(summary)

            st.subheader("🏆 Top 10 Students")
            st.dataframe(top_students(df))
