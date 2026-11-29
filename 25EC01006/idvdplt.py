import pandas as pd
df = pd.read_csv("MOSFET_ID_VDS.csv")
print("---Coloumns---")
print(df.columns)
print("\n--- Shape (Rows, Columns) ---")
print(df.shape)
print("\n--- Data Summary ---")
print(df.describe())