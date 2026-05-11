import pandas as pd

from analysis.data_quality import data_quality_summary
from analysis.data_quality_score import compute_quality_score

from core.primary_key_detector import detect_primary_key
from core.datatype_handler import fix_datatypes


def clean_dataset(df):

    df = df.copy()

    # ----------------------------
    # STEP 1: Remove fully empty rows
    # ----------------------------

    df = df.dropna(how="all")

    # ----------------------------
    # STEP 2: Remove duplicate columns
    # ----------------------------

    df = df.loc[:, ~df.columns.duplicated()]

    # ----------------------------
    # STEP 3: Strip whitespace
    # ----------------------------

    df = df.applymap(
        lambda x: x.strip() if isinstance(x, str) else x
    )

    # ----------------------------
    # STEP 4: Detect Primary Key
    # ----------------------------

    pk_col = detect_primary_key(df)

    dropped_null_pk = 0
    dropped_duplicate_pk = 0

    # ----------------------------
    # STEP 5: Remove PK Issues
    # ----------------------------

    if pk_col:

        dropped_null_pk = df[pk_col].isna().sum()

        df = df[df[pk_col].notna()]

        df["_completeness_"] = df.notna().sum(axis=1)

        before_dup = len(df)

        df = (
            df.sort_values("_completeness_", ascending=False)
            .drop_duplicates(subset=pk_col)
            .drop(columns="_completeness_")
        )

        dropped_duplicate_pk = before_dup - len(df)

    # ----------------------------
    # STEP 6: Fix datatypes
    # ----------------------------

    df = fix_datatypes(df)

    # ----------------------------
    # STEP 7: Try converting remaining numeric strings
    # ----------------------------

    for col in df.columns:

        if col == pk_col:
            continue

        try:
            df[col] = pd.to_numeric(df[col])
        except:
            pass

    # ----------------------------
    # STEP 8: Fill Missing Values
    # ----------------------------

    for col in df.columns:

        if col == pk_col:
            continue

        # Numeric columns
        if df[col].dtype.kind in "biufc":

            median_val = df[col].median()

            if pd.notna(median_val):
                df[col] = df[col].fillna(median_val)

        # Categorical columns
        else:

            mode_series = df[col].mode()

            if not mode_series.empty:
                df[col] = df[col].fillna(mode_series.iloc[0])
            else:
                df[col] = df[col].fillna("Unknown")

    # ----------------------------
    # STEP 9: Build Cleaning Report
    # ----------------------------

    cleaning_report = {
        "Primary Key Used": pk_col if pk_col else "Not detected",
        "Rows Removed (Null PK)": dropped_null_pk,
        "Rows Removed (Duplicate PK)": dropped_duplicate_pk,
        "Final Row Count": len(df)
    }

    return df, cleaning_report


# ------------------------------------------------
# QUALITY METRICS FUNCTION
# ------------------------------------------------

def quality_metrics(df):

    quality = data_quality_summary(df)

    score = compute_quality_score(
        df,
        quality["Missing Percentage (%)"],
        quality["Duplicate Rows"]
    )

    quality["Quality Score"] = score

    return quality