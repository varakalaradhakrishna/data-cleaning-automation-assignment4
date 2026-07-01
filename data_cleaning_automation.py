# Assignment 4: Data Cleaning & Reporting Automation
# Step 1: Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Step 2: Load the data
df = pd.read_csv('sales_raw_data.csv')

# Inspect for issues
print("=== Basic Info ===")
print(f"Shape: {df.shape}")
print(f"\nColumn types:\n{df.dtypes}")

print(f"\n=== Missing Values ===")
print(df.isnull().sum())

print(f"\n=== Duplicate Rows ===")
print(f"Total duplicates: {df.duplicated().sum()}")

print(f"\n=== Sample Data ===")
print(df.head())

print(f"\n=== Basic Statistics ===")
print(df.describe())

# Step 3: Data Cleaning
print("\n=== Cleaning Data ===")

# Remove duplicates
before = len(df)
df = df.drop_duplicates()
after = len(df)
print(f"Duplicates removed: {before - after}")

# Handle missing values
df['Revenue'] = df['Revenue'].fillna(df['Revenue'].median())
df['Unit Price'] = df['Unit Price'].fillna(df['Unit Price'].median())
df['Units Sold'] = df['Units Sold'].fillna(df['Units Sold'].median())

# Standardize text columns (strip spaces, fix capitalization)
df['Region'] = df['Region'].str.strip().str.title()
df['Category'] = df['Category'].str.strip().str.title()
df['Product'] = df['Product'].str.strip().str.title()
df['Month'] = df['Month'].str.strip()

# Remove any rows where Revenue is 0 or negative (invalid data)
invalid = len(df[df['Revenue'] <= 0])
df = df[df['Revenue'] > 0]
print(f"Invalid revenue rows removed: {invalid}")

print(f"Clean dataset shape: {df.shape}")
print("Data cleaning complete!")

# Step 4: Automated Summary Report
print("\n=== AUTOMATED SUMMARY REPORT ===")

# Revenue by Region
region_summary = df.groupby('Region').agg(
    Total_Revenue=('Revenue', 'sum'),
    Avg_Revenue=('Revenue', 'mean'),
    Total_Orders=('Order ID', 'count')
).round(2)
print("\n--- Revenue by Region ---")
print(region_summary)

# Revenue by Category
category_summary = df.groupby('Category').agg(
    Total_Revenue=('Revenue', 'sum'),
    Avg_Revenue=('Revenue', 'mean'),
    Total_Orders=('Order ID', 'count')
).round(2)
print("\n--- Revenue by Category ---")
print(category_summary)

# Top 5 Products
top_products = df.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5)
print("\n--- Top 5 Products by Revenue ---")
print(top_products)

# Monthly trend
monthly = df.groupby('Month No')['Revenue'].sum().reset_index()
print("\n--- Monthly Revenue Trend ---")
print(monthly)
# Step 5: Generate Visual Summaries (auto-saved as image files)
os.makedirs('reports', exist_ok=True)

# Chart 1: Revenue by Region
plt.figure(figsize=(8, 5))
region_summary['Total_Revenue'].plot(kind='bar', color='steelblue', edgecolor='black')
plt.title('Total Revenue by Region', fontweight='bold')
plt.xlabel('Region')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('reports/revenue_by_region.png')
plt.close()
print("Chart 1 saved: revenue_by_region.png")

# Chart 2: Revenue by Category
plt.figure(figsize=(8, 5))
category_summary['Total_Revenue'].plot(kind='bar', color='coral', edgecolor='black')
plt.title('Total Revenue by Category', fontweight='bold')
plt.xlabel('Category')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig('reports/revenue_by_category.png')
plt.close()
print("Chart 2 saved: revenue_by_category.png")

# Chart 3: Monthly Revenue Trend
plt.figure(figsize=(10, 5))
plt.plot(monthly['Month No'], monthly['Revenue'], 'o-', color='green', linewidth=2)
plt.title('Monthly Revenue Trend', fontweight='bold')
plt.xlabel('Month Number')
plt.ylabel('Revenue ($)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('reports/monthly_trend.png')
plt.close()
print("Chart 3 saved: monthly_trend.png")

# Chart 4: Top 5 Products
plt.figure(figsize=(8, 5))
top_products.plot(kind='barh', color='purple', edgecolor='black')
plt.title('Top 5 Products by Revenue', fontweight='bold')
plt.xlabel('Revenue ($)')
plt.tight_layout()
plt.savefig('reports/top_products.png')
plt.close()
print("Chart 4 saved: top_products.png")

print("\nAll charts saved to 'reports' folder!")

# Step 6: Export cleaned data and text report
# Save cleaned CSV
df.to_csv('reports/cleaned_sales_data.csv', index=False)
print("Cleaned data saved: cleaned_sales_data.csv")

# Save automated text report
with open('reports/summary_report.txt', 'w') as f:
    f.write("=== AUTOMATED DATA CLEANING & SUMMARY REPORT ===\n\n")
    f.write(f"Dataset Shape: {df.shape}\n")
    f.write(f"Duplicates Removed: 0\n")
    f.write(f"Invalid Rows Removed: 0\n\n")
    f.write("--- Revenue by Region ---\n")
    f.write(region_summary.to_string())
    f.write("\n\n--- Revenue by Category ---\n")
    f.write(category_summary.to_string())
    f.write("\n\n--- Top 5 Products ---\n")
    f.write(top_products.to_string())
    f.write("\n\n--- Monthly Revenue ---\n")
    f.write(monthly.to_string())

print("Text report saved: summary_report.txt")
print("\n=== ALL AUTOMATION COMPLETE ===")
print("Files saved in 'reports' folder:")
print("  - cleaned_sales_data.csv")
print("  - summary_report.txt")
print("  - revenue_by_region.png")
print("  - revenue_by_category.png")
print("  - monthly_trend.png")
print("  - top_products.png")