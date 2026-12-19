const movieInput = document.getElementById("movieInput");
const recommendBtn = document.getElementById("recommendBtn");
const recommendationList = document.getElementById("recommendationList");
const message = document.getElementById("message");

recommendBtn.addEventListener("click", async function () {
    const movieName = movieInput.value.trim();

    if (movieName === "") {
        message.textContent = "Please enter a movie or TV Show name.";
        recommendationList.innerHTML = "";
        return;
    }

    message.textContent = "Loading recommendations...";
    recommendationList.innerHTML = "";

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/recommend?title=" +
            encodeURIComponent(movieName)
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        message.textContent = "Recommendations for: " + data.title;

        if (data.recommendations.length === 0) {
            recommendationList.textContent = "No recommendations found.";
            return;
        }

        recommendationList.innerHTML = "";

        data.recommendations.forEach(function (item) {
            const card = document.createElement("div");
            card.className = "recommendation-card";

            const title = document.createElement("h3");
            title.textContent = item.title;

            const type = document.createElement("p");
            type.textContent = "Type: " + item.type;

            const score = document.createElement("p");
            score.textContent = "Similarity Score: " + item.score;

            card.appendChild(title);
            card.appendChild(type);
            card.appendChild(score);

            recommendationList.appendChild(card);
        });

    } catch (error) {
        message.textContent = "Could not connect to the recommendation server. Please start the Python server.";
        console.error(error);
    }
});

movieInput.addEventListener("keypress", function (event) {
    if (event.key === "Enter") {
        recommendBtn.click();
    }
});