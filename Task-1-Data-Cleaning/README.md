# Netflix Data Cleaning and Preprocessing

## Project Information
- **Project Name:** Netflix Data Cleaning and Preprocessing
- **Student Name:** Amit Verma
- **Internship Organization:** Auspify Technologies
- **AI Assistance:** ChatGPT (OpenAI)

## 1. Project Overview
This project focuses on cleaning and preprocessing the Netflix Movies and TV Shows dataset using Python and Pandas.

The main objective is to identify missing values, remove duplicate records, standardize text columns, and prepare a clean dataset for further analysis.

## 2. Technologies Used
- Python
- Pandas
- CSV Dataset
- Visual Studio Code

## 3. Dataset Information
- Total Records: 7,787
- Total Columns: 12
- Dataset: Netflix Movies and TV Shows

## 4. Data Cleaning Process
The following operations were performed:

1. Loaded the Netflix dataset using Pandas.
2. Checked missing values in all columns.
3. Removed duplicate records.
4. Replaced missing director, cast, and country values with "Unknown".
5. Replaced missing rating values with the most frequent rating.
6. Converted the date_added column into a standard date format.
7. Standardized text columns by removing extra spaces.
8. Saved the cleaned dataset as a CSV file.

## 5. Results

| Column | Missing Before | Missing After |
|---|---:|---:|
| Director | 2389 | 0 |
| Cast | 718 | 0 |
| Country | 507 | 0 |
| Date Added | 10 | 0 |
| Rating | 7 | 0 |

- Duplicate Records Before Cleaning: 0
- Duplicate Records After Cleaning: 0
- Final Dataset Records: 7,787
- Final Dataset Columns: 12

## 6. Project Structure

```text
Task-1-Data-Cleaning/
├── data/
│   └── netflix_titles.csv
├── output/
│   └── netflix_cleaned.csv
├── data_cleaning.py
├── requirements.txt
└── README.md
```

## 7. Output
The cleaned dataset is saved at:

`output/netflix_cleaned.csv`

## 8. Conclusion
The Netflix dataset was successfully cleaned and preprocessed using Python and Pandas. Missing values were handled, duplicate records were checked, and the final cleaned dataset was generated successfully.

This cleaned dataset can now be used for further Exploratory Data Analysis and other Data Science tasks.