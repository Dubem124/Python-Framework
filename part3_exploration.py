import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the cleaned dataset
df = pd.read_csv(r"C:\Users\USER\Downloads\metadata_cleaned.csv")

print("✅ Cleaned dataset loaded successfully!")
print("Shape:", df.shape)
print("\nColumns:", list(df.columns))

# Step 2: Display summary statistics
print("\n📊 Summary statistics:\n")
print(df.describe(include='all', datetime_is_numeric=True))

# Step 3: Check missing data
print("\n🕳 Missing data per column:\n", df.isnull().sum())

# Step 4: Example visualization - Number of papers per journal
if 'journal' in df.columns:
    journal_counts = df['journal'].value_counts().head(10)
    journal_counts.plot(kind='bar', figsize=(10, 5))
    plt.title("Top 10 Journals with Most Papers")
    plt.xlabel("Journal")
    plt.ylabel("Number of Papers")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()

# Step 5: Optional - publication trends over time
if 'publish_time' in df.columns:
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    year_counts = df['year'].value_counts().sort_index()
    year_counts.plot(kind='line', marker='o', figsize=(8, 5))
    plt.title("Publication Trend Over Time")
    plt.xlabel("Year")
    plt.ylabel("Number of Publications")
    plt.grid(True)
    plt.show()
