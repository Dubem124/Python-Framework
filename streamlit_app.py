import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load cleaned dataset
df = pd.read_csv(r"C:\Users\USER\Documents\CORD19_Project\metadata_cleaned.csv")

# Step 2: Add title to the app
st.title("COVID-19 Research Metadata Dashboard")

# Step 3: Show a brief overview of the dataset
st.write(f"Total records: {len(df)}")
st.write("### Dataset Preview")
st.write(df.head())

# Step 4: Create a sidebar for filtering options
st.sidebar.title("Filter Options")
selected_journal = st.sidebar.selectbox("Select Journal", df['journal'].dropna().unique())

# Filter dataset based on journal selection
filtered_df = df[df['journal'] == selected_journal]

st.sidebar.write(f"Showing {len(filtered_df)} papers from {selected_journal}")

# Step 5: Publication Trend (Line Chart)
st.write("### Publication Trend by Year")
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Group by year and plot
year_counts = df['year'].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(10, 5))
year_counts.plot(kind='line', marker='o', ax=ax)
ax.set_title("Publication Trend by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
plt.grid(True)
st.pyplot(fig)

# Step 6: Top 10 Journals (Bar Chart)
st.write("### Top 10 Journals by Number of Papers")
journal_counts = df['journal'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(10, 5))
journal_counts.plot(kind='bar', ax=ax)
ax.set_title("Top 10 Journals with Most Papers")
ax.set_xlabel("Journal")
ax.set_ylabel("Number of Papers")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
st.pyplot(fig)
