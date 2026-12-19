import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

# 1. Load Netflix Dataset
df = pd.read_csv("data/netflix_titles.csv")

print("\n===== NETFLIX RECOMMENDATION SYSTEM =====\n")

# 2. Select Required Columns
df = df[["title", "type", "director", "cast", "listed_in", "description"]]

# 3. Handle Missing Values
df = df.fillna("")

# 4. Combine Information
df["combined_features"] = (
    df["type"] + " " +
    df["director"] + " " +
    df["cast"] + " " +
    df["listed_in"] + " " +
    df["description"]
)

# 5. Convert Text into Numerical Features
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["combined_features"])

# 6. Calculate Similarity
similarity = cosine_similarity(tfidf_matrix)

# 7. Recommendation Function
def recommend_movies(movie_title, number=5):

    movie_title = movie_title.lower()

    matches = df[df["title"].str.lower() == movie_title]

    if matches.empty:
        print("\nMovie or TV Show not found!")
        return

    index = matches.index[0]

    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    print(f"\nRecommendations for: {df.iloc[index]['title']}\n")

    recommendations = []

    count = 0

    for movie_index, score in scores[1:]:

        recommendations.append({
            "Recommended Title": df.iloc[movie_index]["title"],
            "Content Type": df.iloc[movie_index]["type"],
            "Similarity Score": round(score, 4)
        })

        print(df.iloc[movie_index]["title"])

        count += 1

        if count == number:
            break

    # 8. Save Recommendations to CSV
    os.makedirs("output", exist_ok=True)

    results = pd.DataFrame(recommendations)

    results.to_csv(
        "output/recommendations.csv",
        index=False
    )

    print("\nRecommendations saved successfully!")
    print("File: output/recommendations.csv")


# 9. Display Available Titles
print("Sample Netflix Titles:")
print(df["title"].head(10).to_string(index=False))

# 10. Get User Input
movie_name = input("\nEnter a movie or TV Show name: ")

# 11. Generate Recommendations
recommend_movies(movie_name)