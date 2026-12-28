import pandas as pd

CSV_PATH = "data/dataset.csv"

def load_dataset(path=CSV_PATH):
    data = pd.read_csv(path)
    return data

def clean_dataset(df):
    df = df.drop_duplicates().copy()
    df["horsepower"] = df["horsepower"].fillna(df["horsepower"].mean())
    return df

def summary_by_category(df, category_col, value_col):
    return df.groupby(category_col)[value_col].mean()
