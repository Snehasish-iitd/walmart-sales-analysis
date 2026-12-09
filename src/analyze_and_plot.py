import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

# 1. Pull cleaned data directly from PostgreSQL
engine = create_engine("postgresql+psycopg2://snehasishbala@localhost:5432/walmart_analytics")
df = pd.read_sql("SELECT * FROM walmart_sales", engine)

# 2. Statistical Check: Correlation Matrix on numerical features
num_cols = ["unit_price", "quantity", "total_sales", "rating", "profit_margin"]
corr_matrix = df[num_cols].corr()
print("Correlation Matrix:\n", corr_matrix.round(3))

# Set clean visual style
sns.set_theme(style="whitegrid")

# 3. Chart 1: Total Revenue & Profit by Category
cat_summary = df.groupby("category")[["total_sales"]].sum().sort_values("total_sales", ascending=False).reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(data=cat_summary, x="total_sales", y="category", palette="viridis", hue="category", legend=False)
plt.title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Total Revenue ($)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("plots/category_revenue.png", dpi=300)
plt.close()

# 4. Chart 2: Average Order Value by Payment Method
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="payment_method", y="total_sales", palette="Set2", hue="payment_method", legend=False)
plt.title("Order Value Distribution by Payment Method", fontsize=14, fontweight="bold")
plt.xlabel("Payment Method")
plt.ylabel("Order Value ($)")
plt.tight_layout()
plt.savefig("plots/payment_distribution.png", dpi=300)
plt.close()

# 5. Chart 3: Correlation Heatmap
plt.figure(figsize=(7, 5))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Feature Correlation Heatmap", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("plots/correlation_heatmap.png", dpi=300)
plt.close()

print("\nSuccess! Charts saved to the 'plots/' folder.")