import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv("data/SampleSuperstore.csv")

# Show first 5 rows
print(df.head())

# Create a bar chart of sales by category
sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8,5))
sales.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()

# Save the chart
plt.savefig("charts/sales_by_category.png")
plt.show()

plt.figure(figsize=(6,6))
sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales Distribution by Category")
plt.ylabel("")
plt.savefig("charts/sales_pie.png")
plt.show()

# Histogram - Sales Distribution
plt.figure(figsize=(8,5))
plt.hist(df["Sales"], bins=20)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.savefig("charts/sales_histogram.png")
plt.show()