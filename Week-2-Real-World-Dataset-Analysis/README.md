# Real-World Dataset Analysis Using Python

**Internship:** Codomax Digital Solutions  
**Module:** 2 – Week 2  
**Project:** Titanic Dataset Analysis

## Overview
This project analyzes the public Titanic passenger dataset using Python. It covers data exploration, missing-value and duplicate checks, data cleaning, filtering, sorting, grouping, aggregation, relationship analysis, and visualization.

## Dataset
The project uses the Titanic dataset hosted in the public `mwaskom/seaborn-data` GitHub repository. The program automatically downloads it into `data/titanic.csv` the first time it runs, if the local file is not present. An internet connection is required for this first run.

## Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Features
1. Loads and explores a real-world CSV dataset.
2. Displays dataset dimensions, column information, and statistical summary.
3. Checks missing values and duplicate rows.
4. Removes duplicate rows and fills missing values.
5. Filters and sorts passenger records.
6. Groups data to compare survival rates by gender and passenger class.
7. Calculates correlations between numeric variables.
8. Generates charts and saves them in `outputs/`.
9. Exports the cleaned dataset and an analysis summary.

## Folder Structure
```text
Week-2-Real-World-Dataset-Analysis/
├── data/
├── outputs/
├── main.py
├── requirements.txt
└── README.md
```

## How to Run
Open this folder in VS Code and run these commands in the terminal:

```bash
pip install -r requirements.txt
python main.py
```

The first run downloads the dataset. Generated charts, cleaned data, and the summary are saved in the `outputs` folder.

## Data Cleaning Note
Duplicate rows are removed. Missing numeric values are filled with the median of their column, and missing text values are filled with the most frequent value (mode). These are simple educational cleaning choices and are documented in the source code.
