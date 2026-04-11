import pandas as pd

def load_data():
    df = pd.read_csv("dataset.csv")
    X = df["value"].values.reshape(-1, 1)
    y = df["label"].values
    return X, y