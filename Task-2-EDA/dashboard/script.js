// Netflix EDA Dashboard
// Created by Amit Verma

console.log("Netflix EDA Dashboard Loaded Successfully!");

// Dashboard information
const projectInfo = {
    totalTitles: 7787,
    movies: 5377,
    tvShows: 2410,
    totalColumns: 12
};

console.log("Project Summary:", projectInfo);

// Check dashboard images
const charts = document.querySelectorAll(".chart-section img");

charts.forEach((chart) => {
    chart.addEventListener("load", () => {
        console.log(chart.alt + " loaded successfully.");
    });

    chart.addEventListener("error", () => {
        console.log("Error loading: " + chart.alt);
    });
});