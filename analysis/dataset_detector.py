def detect_dataset_type(df):
    cols = [c.lower() for c in df.columns]

    if any("salary" in c for c in cols) and any("employee" in c for c in cols):
        return "employee"

    if any("marks" in c for c in cols) or any("grade" in c for c in cols):
        return "student"

    return "generic"
