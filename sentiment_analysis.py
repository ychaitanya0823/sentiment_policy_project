import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample dataset (replace with your actual data)
data = {
    'Category': ['AI Regulation', 'Climate Policy', 'Healthcare Reform', 'Tax Policy', 'Education Funding'],
    'Tweets': [540, 320, 420, 210, 390]
}
df = pd.DataFrame(data)

# Calculate percentages
df['Percentage'] = (df['Tweets'] / df['Tweets'].sum()) * 100

# Sort data for cleaner visualization
df = df.sort_values('Tweets', ascending=False)

# Set style
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6), dpi=300)

# Create barplot
barplot = sns.barplot(
    x='Category',
    y='Tweets',
    data=df,
    palette='coolwarm'
)

# Add percentage labels on top
for index, row in df.iterrows():
    plt.text(
        x=index,
        y=row['Tweets'] + 5,
        s=f"{row['Percentage']:.1f}%",
        ha='center',
        fontsize=11,
        fontweight='bold'
    )

# Titles and labels
plt.title("Public Opinion on Key Policies (Twitter Analysis)", fontsize=16, fontweight='bold')
plt.ylabel("Number of Tweets", fontsize=12)
plt.xlabel("")
plt.xticks(rotation=20, ha='right', fontsize=11)
plt.tight_layout()

# Save high-resolution image
plt.savefig("policy_tweets_analysis.png", dpi=300)
plt.show()
