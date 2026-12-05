import pandas as pd


def remove_duplicates(df):
    """Remove duplicate rows from a dataset."""
    return df.drop_duplicates()


def handle_missing_values(df):
    """Fill missing numeric values with median and categorical values with mode."""
    df = df.copy()

    for column in df.columns:
        if df[column].isnull().any():
            if pd.api.types.is_numeric_dtype(df[column]):
                df[column] = df[column].fillna(df[column].median())
            else:
                mode_values = df[column].mode()
                if not mode_values.empty:
                    df[column] = df[column].fillna(mode_values[0])

    return df


def clean_column_names(df):
    """Standardize column names."""
    df = df.copy()
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df