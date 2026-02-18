import pandas as pd

WORD_TO_NUMBER = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "twenty": 20,
    "thirty": 30,
    "forty": 40,
    "fifty": 50,
    "sixty": 60,
    "seventy": 70,
    "eighty": 80,
    "ninety": 90
}

def fix_datatypes(df):
    df = df.copy()

    for col in df.columns:
        if df[col].dtype == object:
            # Normalize text
            cleaned = df[col].astype(str).str.strip().str.lower()

            # Convert word numbers
            converted = cleaned.map(WORD_TO_NUMBER)

            # Replace where conversion succeeded
            df[col] = converted.combine_first(
                pd.to_numeric(cleaned, errors="coerce")
            )

            # Convert column if majority numeric
            if df[col].notna().sum() > len(df) * 0.6:
                df[col] = pd.to_numeric(df[col], errors="coerce")

    return df
