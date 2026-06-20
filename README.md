# Student Performance Analysis

## Overview

This project analyzes student performance data using Python, Pandas, and Matplotlib. The goal is to identify performance trends, compare subject-wise scores, analyze gender-based performance differences, and visualize insights using charts.

## Features

* Load and process student performance data from a CSV dataset.
* Calculate average scores for Math, Reading, and Writing.
* Analyze gender-wise academic performance.
* Identify the best-performing subject based on average scores.
* Visualize data using bar charts and pie charts.
* Perform correlation analysis between subjects.

## Technologies Used

* Python
* Pandas
* Matplotlib

## Project Structure

Student-Performance-Analysis/

├── data/

│ └── StudentsPerformance.csv

├── charts/

│ ├── average_scores.png

│ ├── gender_performance.png

│ ├── subject_comparison.png

│ └── gender_distribution.png

├── analysis.py

├── requirements.txt

└── README.md

## Analysis Performed

### 1. Average Score Analysis

Calculated average scores for Math, Reading, and Writing subjects.

### 2. Gender-wise Performance Analysis

Compared academic performance between male and female students.

### 3. Best Subject Identification

Determined the highest-performing subject based on average scores.

### 4. Gender Distribution Analysis

Visualized student distribution using a pie chart.

### 5. Correlation Analysis

Measured relationships between Math, Reading, and Writing scores.

## Key Insights

* Reading achieved the highest average score.
* Female students outperformed male students across all subjects.
* Reading and Writing scores showed a very strong positive correlation.
* Strong positive relationships were observed among all academic subjects.

## How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Run the analysis script:

python analysis.py

## Future Improvements

* Add more advanced visualizations.
* Create interactive dashboards.
* Apply machine learning models for performance prediction.
* Perform deeper exploratory data analysis (EDA).

## Author

Developed by Chanchal.
