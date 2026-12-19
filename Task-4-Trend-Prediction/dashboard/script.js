const predictions = [
    { year: 2022, content: 337 },
    { year: 2023, content: 344 },
    { year: 2024, content: 350 },
    { year: 2025, content: 356 },
    { year: 2026, content: 362 }
];

const predictionTable = document.getElementById("predictionTable");

predictions.forEach(item => {
    const row = document.createElement("tr");

    row.innerHTML = `
        <td>${item.year}</td>
        <td>${item.content}</td>
    `;

    predictionTable.appendChild(row);
});