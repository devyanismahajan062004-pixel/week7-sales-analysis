import numpy as np

def clean_data(df):
    if df is None:
        return df

    # Remove duplicates
    df = df.drop_duplicates()

    # Fill numeric missing values with median
    num_cols = df.select_dtypes(include=[np.number]).columns
    for col in num_cols:
        df[col].fillna(df[col].median(), inplace=True)

    # Fill categorical missing values with mode
    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        df[col].fillna(df[col].mode()[0], inplace=True)

    return df