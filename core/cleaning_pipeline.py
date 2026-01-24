import pandas as pd
from analysis.data_quality import data_quality_summary
from analysis.data_quality_score import compute_quality_score

def clean_dataset(df):
    cleaned_df = df.copy()

    # Remove duplicate rows
    cleaned_df = cleaned_df.drop_duplicates()

    # Handle missing values
    for col in cleaned_df.columns:
        if cleaned_df[col].dtype.kind in "biufc":
            cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())
        else:
            cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode().iloc[0])

    return cleaned_df

def quality_metrics(df):
    quality = data_quality_summary(df)
    score = compute_quality_score(
        df,
        quality["Missing Percentage (%)"],
        quality["Duplicate Rows"]
    )
    quality["Quality Score"] = score
    return quality
