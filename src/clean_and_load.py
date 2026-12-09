import pandas as pd
from sqlalchemy import create_engine

# 1. Read the raw Kaggle CSV
df = pd.read_csv("data/Walmart.csv")
print(f"Raw dataset shape: {df.shape}")

# 2. Standardize column names to lowercase with underscores
df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

# 3. Remove duplicate rows and missing values
print(f"Duplicates removed: {df.duplicated().sum()}")
df.drop_duplicates(inplace=True)

print("\nMissing values before drop:\n", df.isnull().sum())
df.dropna(inplace=True)

# 4. Clean unit_price (remove '$' sign and convert string to float)
df["unit_price"] = df["unit_price"].astype(str).str.replace("$", "", regex=False).astype(float)

# 5. Create total_sales column & convert date strings to proper datetime format
df["total_sales"] = (df["unit_price"] * df["quantity"]).round(2)
df["date"] = pd.to_datetime(df["date"], format="%d/%m/%y")

print(f"\nCleaned dataset shape: {df.shape}")
print("Columns:", df.columns.tolist())

# 6. Save clean backup CSV & load into PostgreSQL
df.to_csv("data/walmart_clean.csv", index=False)

engine = create_engine("postgresql+psycopg2://snehasishbala@localhost:5432/walmart_analytics")
df.to_sql("walmart_sales", engine, if_exists="replace", index=False)

print("\nSuccess! Table 'walmart_sales' is now live in PostgreSQL.")