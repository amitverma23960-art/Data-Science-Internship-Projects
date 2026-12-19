// Netflix Data Cleaning Dashboard
// Created by Amit Verma

document.addEventListener("DOMContentLoaded", () => {
    loadNetflixData();
});

// Load cleaned Netflix CSV dataset
async function loadNetflixData() {
    const previewBody = document.getElementById("previewBody");

    try {
        const response = await fetch("../output/netflix_cleaned.csv");

        if (!response.ok) {
            throw new Error("Dataset could not be loaded.");
        }

        const csvText = await response.text();

        const records = parseCSV(csvText);

        if (records.length < 2) {
            throw new Error("Dataset is empty.");
        }

        const headers = records[0].map(header => header.trim());

        const data = records.slice(1).map(row => {
            const record = {};

            headers.forEach((header, index) => {
                record[header] = row[index] ?? "";
            });

            return record;
        });

        displayStatistics(data);
        displayPreview(data);

    } catch (error) {
        console.error("Dashboard Error:", error);

        previewBody.innerHTML = `
            <tr>
                <td colspan="6">
                    Unable to load dataset. Please run the dashboard using VS Code Live Server.
                </td>
            </tr>
        `;
    }
}

// Proper CSV parser that handles commas and quoted values
function parseCSV(text) {
    const rows = [];
    let row = [];
    let value = "";
    let insideQuotes = false;

    for (let i = 0; i < text.length; i++) {
        const char = text[i];
        const nextChar = text[i + 1];

        if (char === '"' && insideQuotes && nextChar === '"') {
            value += '"';
            i++;
        } else if (char === '"') {
            insideQuotes = !insideQuotes;
        } else if (char === "," && !insideQuotes) {
            row.push(value);
            value = "";
        } else if ((char === "\n" || char === "\r") && !insideQuotes) {
            if (char === "\r" && nextChar === "\n") {
                i++;
            }

            row.push(value);

            if (row.some(item => item.trim() !== "")) {
                rows.push(row);
            }

            row = [];
            value = "";
        } else {
            value += char;
        }
    }

    if (value.length > 0 || row.length > 0) {
        row.push(value);
        rows.push(row);
    }

    return rows;
}

// Calculate dashboard statistics
function displayStatistics(data) {
    const totalTitles = data.length;

    const totalMovies = data.filter(item =>
        item.type?.trim() === "Movie"
    ).length;

    const totalShows = data.filter(item =>
        item.type?.trim() === "TV Show"
    ).length;

    document.getElementById("totalTitles").textContent =
        totalTitles.toLocaleString("en-IN");

    document.getElementById("totalMovies").textContent =
        totalMovies.toLocaleString("en-IN");

    document.getElementById("totalShows").textContent =
        totalShows.toLocaleString("en-IN");
}

// Display first 10 cleaned records
function displayPreview(data) {
    const previewBody = document.getElementById("previewBody");

    const firstTen = data.slice(0, 10);

    previewBody.innerHTML = "";

    firstTen.forEach(item => {
        const row = document.createElement("tr");

        const values = [
            item.show_id,
            item.title,
            item.type,
            item.country,
            item.release_year,
            item.rating
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value || "Unknown";
            row.appendChild(cell);
        });

        previewBody.appendChild(row);
    });
}