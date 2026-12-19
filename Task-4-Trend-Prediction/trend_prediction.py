import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from sklearn.linear_model import LinearRegression

# Create output folder
os.makedirs("output", exist_ok=True)

# Load Netflix dataset
df = pd.read_csv("data/netflix_titles.csv")

print("\n===== NETFLIX TREND PREDICTION ANALYSIS =====\n")

# Convert release_year into numeric format
df["release_year"] = pd.to_numeric(
    df["release_year"], errors="coerce"
)

df = df.dropna(subset=["release_year"])
df["release_year"] = df["release_year"].astype(int)

# Count content released each year
yearly_data = df.groupby(
    ["release_year", "type"]
).size().unstack(fill_value=0)

# Ensure both columns exist
for content_type in ["Movie", "TV Show"]:
    if content_type not in yearly_data.columns:
        yearly_data[content_type] = 0

yearly_data = yearly_data[
    ["Movie", "TV Show"]
]

yearly_data["Total"] = (
    yearly_data["Movie"] +
    yearly_data["TV Show"]
)

# Save yearly analysis
yearly_data.to_csv(
    "output/yearly_content_trends.csv"
)

print("Yearly Content Data:")
print(yearly_data.tail(10))

# Prepare data for prediction
X = yearly_data.index.values.reshape(-1, 1)
y = yearly_data["Total"].values

# Train Linear Regression Model
model = LinearRegression()
model.fit(X, y)

# Predict next five years
last_year = int(yearly_data.index.max())

future_years = np.arange(
    last_year + 1,
    last_year + 6
).reshape(-1, 1)

future_predictions = model.predict(future_years)

future_predictions = np.maximum(
    future_predictions, 0
)

# Create prediction dataframe
prediction_df = pd.DataFrame({
    "Year": future_years.flatten(),
    "Predicted Content": np.round(
        future_predictions
    ).astype(int)
})

prediction_df.to_csv(
    "output/future_predictions.csv",
    index=False
)

print("\nFuture Trend Predictions:")
print(prediction_df)

# Graph 1: Historical Trends
plt.figure(figsize=(12, 6))

plt.plot(
    yearly_data.index,
    yearly_data["Movie"],
    label="Movies"
)

plt.plot(
    yearly_data.index,
    yearly_data["TV Show"],
    label="TV Shows"
)

plt.title("Netflix Content Release Trends")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.legend()
plt.grid(True)

plt.savefig(
    "output/content_trends.png",
    bbox_inches="tight"
)

plt.show()

# Graph 2: Future Prediction
plt.figure(figsize=(10, 6))

plt.plot(
    yearly_data.index,
    yearly_data["Total"],
    label="Historical Content"
)

plt.plot(
    prediction_df["Year"],
    prediction_df["Predicted Content"],
    marker="o",
    linestyle="--",
    label="Predicted Content"
)

plt.title("Netflix Future Content Trend Prediction")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.legend()
plt.grid(True)

plt.savefig(
    "output/future_trend_prediction.png",
    bbox_inches="tight"
)

plt.show()

print("\nAnalysis completed successfully!")
print("Output files saved in the output folder.")