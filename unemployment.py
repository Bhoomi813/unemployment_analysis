import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("Unemployment in India.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Dataset Information
print("First 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistics:")
print(df.describe())

# Average unemployment rate by region
region_avg = df.groupby("Region")["Estimated Unemployment Rate (%)"].mean()

# Plot
plt.figure(figsize=(12,6))
region_avg.sort_values().plot(kind="bar")

plt.title("Average Unemployment Rate by Region")
plt.xlabel("Region")
plt.ylabel("Unemployment Rate (%)")
plt.tight_layout()

plt.show()