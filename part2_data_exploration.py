import pandas as pd

# Step 1: Load the dataset (update the path if needed)
df = pd.read_csv(r"C:\Users\USER\Downloads\metadata.csv")

print("✅ Original dataset loaded successfully!")
print("Shape:", df.shape)
print("\nMissing values per column:\n", df.isnull().sum())

# Step 2: Drop completely empty rows
df.dropna(how='all', inplace=True)

# Step 3: Fill or remove missing data in important columns
# Example: Replace missing authors or journals with "Unknown"
if 'authors' in df.columns:
    df['authors'].fillna('Unknown', inplace=True)
if 'journal' in df.columns:
    df['journal'].fillna('Unknown', inplace=True)

# Step 4: Remove duplicates (if any)
df.drop_duplicates(inplace=True)

# Step 5: Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Step 6: Convert date columns to proper datetime format (if present)
for col in df.columns:
    if 'date' in col:
        df[col] = pd.to_datetime(df[col], errors='coerce')

# Step 7: Save the cleaned data
cleaned_path = r"C:\Users\USER\Downloads\metadata_cleaned.csv"
df.to_csv(cleaned_path, index=False)

print("\n✅ Data cleaning completed!")
print("Cleaned file saved to:", cleaned_path)
print("New shape:", df.shape)
print("\nPreview of cleaned data:\n", df.head())
