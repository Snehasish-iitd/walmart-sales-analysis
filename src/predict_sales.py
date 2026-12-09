import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Load data from PostgreSQL
engine = create_engine("postgresql+psycopg2://snehasishbala@localhost:5432/walmart_analytics")
df = pd.read_sql("SELECT * FROM walmart_sales", engine)

# 2. Extract hour and day_of_week from date/time
df["hour"] = pd.to_datetime(df["time"], format="%H:%M:%S").dt.hour
df["day_of_week"] = pd.to_datetime(df["date"]).dt.dayofweek

# 3. Select features & target (avoiding unit_price * quantity leakage!)
# Goal: Predict total_sales using only store, category, payment, and timing context
features = ["branch", "city", "category", "payment_method", "rating", "profit_margin", "hour", "day_of_week"]
X = pd.get_dummies(df[features], drop_first=True)
y = df["total_sales"]

# 4. Train/Test Split (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Train a Random Forest Regressor
model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# 6. Evaluate
preds = model.predict(X_test)
mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)

print(f"Mean Absolute Error (MAE): ${mae:.2f}")
print(f"R² Score: {r2:.3f}")

# 7. Top 5 Most Important Features
importances = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\nTop 5 Features Driving Order Value:")
print(importances.head(5).round(3))