import pandas as pd

def find_salary_column(df):
    keywords = ["salary", "ctc", "pay", "wage", "income"]

    for col in df.columns:
        if any(k in col.lower() for k in keywords):
            return col

    numeric_cols = df.select_dtypes(include=["number"]).columns
    return numeric_cols[0] if len(numeric_cols) > 0 else None


def employee_summary(df):
    salary_col = find_salary_column(df)

    if salary_col is None:
        return {"Error": "No salary column detected"}

    return {
        "Salary Column Used": salary_col,
        "Total Employees": len(df),
        "Average Salary": round(df[salary_col].mean(), 2),
        "Highest Salary": df[salary_col].max(),
        "Lowest Salary": df[salary_col].min()
    }


def payroll_list(df):
    salary_col = find_salary_column(df)

    if salary_col is None:
        return df

    return df.assign(Employee_ID=df.index + 1)[["Employee_ID", salary_col]]


def top_10_paid(df):
    salary_col = find_salary_column(df)

    if salary_col is None:
        return df

    return df.sort_values(by=salary_col, ascending=False).head(10)
