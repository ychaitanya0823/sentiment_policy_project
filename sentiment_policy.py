import pandas as pd

# Load JSON file
df = pd.read_json("tweets.small.json", lines=True)

# Show first few rows
print("First 5 rows of data:")
print(df.head())

# Show column names
print("\nColumns in dataset:")
print(df.columns)

# Keep only tweet ID and text columns (adjust 'text' if different name)
if 'text' in df.columns:
    df = df[['id', 'text']]
else:
    # If 'full_text' exists instead of 'text'
    df = df[['id', 'full_text']].rename(columns={'full_text': 'text'})

# Remove rows with missing text
df.dropna(subset=['text'], inplace=True)

print("\nDataset shape after cleaning:", df.shape)
print(df.head())
