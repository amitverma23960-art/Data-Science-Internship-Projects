# Project: Netflix Data Cleaning & Preprocessing
# AI Assistance: ChatGPT (OpenAI)
# Student: Amit Verma
# Purpose: Data Cleaning and Preprocessing

import pandas as pd
import os

# Step 1: Load Netflix Dataset
input_file = "data/netflix_titles.csv"
df = pd.read_csv(input_file)

print("Original Dataset Shape:", df.shape)

# Step 2: Check Missing Values
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Step 3: Remove Duplicate Records
df = df.drop_duplicates()

# Step 4: Handle Missing Values
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna(df["rating"].mode()[0])

# Step 5: Convert Date Format
df["date_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
)

# Step 6: Format Dates and Handle Missing Values
df["date_added"] = (
    df["date_added"]
    .dt.strftime("%Y-%m-%d")
    .fillna("Unknown")
)

# Step 7: Standardize Text Columns
text_columns = [
    "type", "title", "director",
    "cast", "country", "listed_in"
]

for column in text_columns:
    df[column] = df[column].astype(str).str.strip()

# Step 8: Check Missing Values After Cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Records After Cleaning:", df.duplicated().sum())

# Step 9: Save Cleaned Dataset
os.makedirs("output", exist_ok=True)

output_file = "output/netflix_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nCleaned Dataset Shape:", df.shape)
print("Cleaned Dataset Saved Successfully:", output_file)