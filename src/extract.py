import pandas as pd

def extract(caminho):
    df = pd.read_csv(caminho)
    df.columns = df.columns.str.strip().str.lower()
    return df
