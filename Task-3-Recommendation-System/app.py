import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
CORS(app)

# Load Netflix dataset
df = pd.read_csv("data/netflix_titles.csv")

df = df[[
    "title", "type", "director",
    "cast", "listed_in", "description"
]]

df = df.fillna("")

# Combine features
df["combined_features"] = (
    df["type"] + " " +
    df["director"] + " " +
    df["cast"] + " " +
    df["listed_in"] + " " +
    df["description"]
)

# TF-IDF
tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["combined_features"])

@app.route("/")
def home():
    return jsonify({
        "message": "Netflix Recommendation API is running!"
    })

@app.route("/recommend", methods=["GET"])
def recommend():

    movie_title = request.args.get("title", "").strip()

    if not movie_title:
        return jsonify({
            "error": "Please enter a movie or TV Show name."
        }), 400

    matches = df[
        df["title"].str.lower() == movie_title.lower()
    ]

    if matches.empty:
        return jsonify({
            "error": "Movie or TV Show not found!"
        }), 404

    index = matches.index[0]

    scores = cosine_similarity(
        tfidf_matrix[index],
        tfidf_matrix
    ).flatten()

    similar_indices = scores.argsort()[::-1]

    recommendations = []

    for movie_index in similar_indices:

        if movie_index == index:
            continue

        recommendations.append({
            "title": df.iloc[movie_index]["title"],
            "type": df.iloc[movie_index]["type"],
            "score": round(float(scores[movie_index]), 4)
        })

        if len(recommendations) == 5:
            break

    return jsonify({
        "title": df.iloc[index]["title"],
        "recommendations": recommendations
    })

if __name__ == "__main__":
    app.run(debug=True)