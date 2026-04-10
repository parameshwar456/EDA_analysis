# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("sales_data.csv")

# -----------------------------
# Basic Information
# -----------------------------
print("First 5 rows:\n", data.head())
print("\nDataset Info:\n")
print(data.info())

print("\nStatistical Summary:\n", data.describe())

# -----------------------------
# Check Missing Values
# -----------------------------
print("\nMissing Values:\n", data.isnull().sum())

# -----------------------------
# Total Sales by Region
# -----------------------------
region_sales = data.groupby("Region")["Sales"].sum()
print("\nSales by Region:\n", region_sales)

region_sales.plot(kind='bar')
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.show()

# -----------------------------
# Total Profit by Category
# -----------------------------
category_profit = data.groupby("Category")["Profit"].sum()
print("\nProfit by Category:\n", category_profit)

category_profit.plot(kind='bar')
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.show()

# -----------------------------
# Sales vs Profit (Scatter)
# -----------------------------
plt.scatter(data["Sales"], data["Profit"])
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.title("Sales vs Profit")
plt.show()

# -----------------------------
# Correlation
# -----------------------------
corr = data.corr(numeric_only=True)
print("\nCorrelation:\n", corr)

# -----------------------------
# Insights
# -----------------------------
print("\nInsights:")
print("- Identify which region has highest sales.")
print("- Check which category gives more profit.")
print("- Observe relationship between sales and profit.")