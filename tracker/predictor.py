"""Project first ML model - L9."""

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor

TARGET = "mpg"
CAT_COLS = ["origin"]

def prepare_data(df):
    """Prepare data for the model."""
    clean = df.dropna(subset=[TARGET]).copy()
    clean = clean.drop(columns=["name"], errors="ignore")
    X = clean.drop(columns=[TARGET])
    X = pd.get_dummies(X, columns=CAT_COLS, dtype=float)
    y = clean[TARGET]
    return X, y

def train_model(X, y, kind="linear"):
    """Train and return a model."""
    if kind == "tree":
        model = DecisionTreeRegressor(max_depth=3, random_state=0)
    else:
        model = LinearRegression()

    model.fit(X, y)
    return model
