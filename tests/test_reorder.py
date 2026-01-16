import pandas as pd
from utils.reorder import reorder_after

df = pd.DataFrame({
    "a": [1],
    "x": [10],
    "y": [20],
    "b": [2],
    "c": [3]
})

new_df = reorder_after(df, "a", ["x", "y"])

assert list(new_df.columns) == ["a", "x", "y", "b", "c"]

