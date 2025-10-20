import pandas as pd

# Load your cleaned dataset
df = pd.read_csv(r"C:\Users\USER\Downloads\metadata_cleaned.csv")

print("✅ Dataset loaded for insights.")
print("Rows:", len(df))
print("Columns:", list(df.columns))

# 1️⃣ Number of unique journals
if 'journal' in df.columns:
    num_journals = df['journal'].nunique()
    print(f"\n📰 Number of unique journals: {num_journals}")

# 2️⃣ Most common authors
if 'authors' in df.columns:
    top_authors = df['authors'].value_counts().head(5)
    print("\n👩‍🔬 Top 5 most frequent authors:")
    print(top_authors)

# 3️⃣ Publication trend (per year)
if 'publish_time' in df.columns:
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year
    year_counts = df['year'].value_counts().sort_index()
    print("\n📈 Publications per year:")
    print(year_counts.tail(10))

# 4️⃣ Word frequency in titles
if 'title' in df.columns:
    from collections import Counter
    import re

    titles = " ".join(df['title'].dropna().astype(str))
    words = re.findall(r'\b[a-zA-Z]{4,}\b', titles.lower())
    common_words = Counter(words).most_common(10)
    print("\n🧩 Most common words in paper titles:")
    for word, count in common_words:
        print(f"{word}: {count}")
year_counts.to_csv(r"C:\Users\USER\Downloads\publication_trends.csv")
print("✅ Publication trends saved successfully!")
