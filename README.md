# Task 2 - Exploratory Data Analysis (EDA)

## Project
Student Performance Analysis using Python.

## Dataset note
`student_performance.csv` contains 300 **synthetic demonstration records**.
It was created because no company dataset was supplied. Do not describe it as
real company/student data. Replace it with an authorized dataset if one is
provided, keeping the expected column names or updating `main.py` accordingly.

## Requirements
- Python 3.9 or later
- pandas
- numpy
- matplotlib
- seaborn

## Run on Windows (Command Prompt)
1. Extract this ZIP file.
2. Open the extracted `Task_2_EDA_Student_Performance` folder.
3. Click the folder address bar, type `cmd`, and press Enter.
4. Run:

```bash
py -m pip install -r requirements.txt
py main.py
```

If `py` is not recognized, try:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Output
The script creates an `output` folder containing:
- descriptive_statistics.csv
- missing_values.csv
- outlier_analysis.csv
- EDA_Summary_Report.txt
- final_score_distribution.png
- average_score_by_department.png
- attendance_vs_final_score.png
- correlation_heatmap.png
- score_boxplot.png

## What the analysis does
1. Loads the CSV dataset with Pandas.
2. Displays dataset dimensions, data types, and sample records.
3. Calculates descriptive statistics (count, mean, standard deviation,
   quartiles, median, and mode).
4. Counts missing values and their percentages.
5. Detects potential numerical outliers with the IQR method.
6. Creates five visualizations.
7. Writes a short summary report with calculated findings.

## Important
Outliers are flagged for investigation; they are not automatically deleted.
Missing values are reported; they are not automatically filled or removed.
