pip install pandas seaborn matplotlib

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Load the Dataset (Replace 'dataset.csv' with your actual file name)
df = pd.read_csv("dataset.csv")

# Print basic structural info to terminal
print("--- Dataset Overview ---")
print(df.info())
print("\n--- Statistical Summary ---")
print(df.describe())

# Set a clean visual theme
sns.set_theme(style="whitegrid")

# Numeric Distribution (Histogram)
# Shows the spread and shape of the first numerical column
num_cols = df.select_dtypes(include=["number"]).columns
if len(num_cols) > 0:
    plt.figure(figsize=(6, 4))
    sns.histplot(df[num_cols[0]], kde=True, color="skyblue")
    plt.title(f"Distribution of {num_cols[0]}")
    plt.savefig("1_distribution.png")
    plt.close()

#  Relationship Plot (Scatter/Box plot)
# Shows the connection between the first two numeric variables
if len(num_cols) >= 2:
    plt.figure(figsize=(6, 4))
    sns.scatterplot(x=df[num_cols[0]], y=df[num_cols[1]], alpha=0.7)
    plt.title(f"{num_cols[0]} vs {num_cols[1]}")
    plt.savefig("2_relationship.png")
    plt.close()

# Heatmap Correlation Matrix
# Instantly uncovers linear trends across all numerical fields
if len(num_cols) > 1:
    plt.figure(figsize=(8, 6))
    sns.heatmap(df[num_cols].corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Matrix Heatmap")
    plt.savefig("3_correlation_matrix.png")
    plt.close()

print("\nVisualizations successfully saved as PNG files!")

