# Project: Netflix Exploratory Data Analysis
# AI Assistance: ChatGPT (OpenAI)
# Student: Amit Verma

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Load Dataset
df = pd.read_csv("data/netflix_titles.csv")

print("\n========== NETFLIX DATASET ANALYSIS ==========\n")

# 2. Dataset Information
print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# 3. Movies and TV Shows Count
print("\nContent Type Distribution:")
print(df["type"].value_counts())

# 4. Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 5. Top 10 Countries
countries = df["country"].dropna().str.split(", ").explode()
top_countries = countries.value_counts().head(10)

print("\nTop 10 Countries:")
print(top_countries)

# 6. Movies vs TV Shows Chart
os.makedirs("output", exist_ok=True)

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="type")
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("output/content_distribution.png")
plt.close()

# 7. Top 10 Countries Chart
plt.figure(figsize=(10, 6))
top_countries.sort_values().plot(kind="barh")
plt.title("Top 10 Countries on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("output/top_countries.png")
plt.close()

print("\nAnalysis completed successfully!")
print("Charts saved in the output folder.")