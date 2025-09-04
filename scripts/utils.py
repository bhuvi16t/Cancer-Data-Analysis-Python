# Helper functions
import pandas as pd

def top_n_categories(df: pd.DataFrame, col: str, n=10):
    return df[col].value_counts().head(n).index.tolist()
