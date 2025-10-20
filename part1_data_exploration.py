# =============================================
# PART 1: Data Loading and Basic Exploration
# =============================================

# 1. Import necessary libraries
import pandas as pd

# 2. Load the dataset
# ⚠️ Replace the path below if your file is in a different folder
file_path = r"C:\Users\USER\Downloads\metadata.csv"
df = pd.read_csv(file_path)

# 3. View the first few rows
print("----- FIRST 5 ROWS -----")
print(df.head())

# 4. Check the number of rows and columns
print("\n----- DATAFRAME DIMENSIONS -----")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# 5. View all column names and their data types
print("\n----- DATA TYPES -----")
print(df.dtypes)

# 6. Check for missing (NaN) values in each column
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

# 7. Generate summary statistics for numerical columns
print("\n----- BASIC STATISTICS -----")
print(df.describe())

# 8. Check for duplicate rows (optional)
duplicates = df.duplicated().sum()
print(f"\n----- DUPLICATE ROWS -----\n{duplicates}")

# 9. View basic info (memory usage, column types)
print("\n----- DATAFRAME INFO -----")
df.info()
