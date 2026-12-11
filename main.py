"""
TASK 2: EXPLORATORY DATA ANALYSIS (EDA)

Dataset note:
The included 300-row dataset is synthetic demonstration data created for this
project because no company dataset was supplied. Replace the CSV with an
authorized real dataset before making real-world business claims.
"""

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "student_performance.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)


def load_data():
    """Load the CSV file and return a DataFrame."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}\n"
            "Keep student_performance.csv in the same folder as main.py."
        )
    data = pd.read_csv(DATA_FILE)
    if data.empty:
        raise ValueError("The dataset is empty.")
    return data


def descriptive_analysis(data):
    """Print and save basic dataset information and descriptive statistics."""
    print("\n" + "=" * 65)
    print("1. DATASET OVERVIEW")
    print("=" * 65)
    print(f"Number of rows    : {data.shape[0]}")
    print(f"Number of columns : {data.shape[1]}")
    print("\nColumn data types:")
    print(data.dtypes)
    print("\nFirst five records:")
    print(data.head().to_string(index=False))

    numeric = data.select_dtypes(include=np.number)
    stats = numeric.describe().T
    stats["median"] = numeric.median()
    stats["mode"] = numeric.mode().iloc[0]
    stats.to_csv(OUTPUT_DIR / "descriptive_statistics.csv")
    print("\nDescriptive statistics:")
    print(stats.round(2).to_string())


def missing_value_analysis(data):
    """Identify missing values in each column."""
    print("\n" + "=" * 65)
    print("2. MISSING VALUE ANALYSIS")
    print("=" * 65)
    missing = pd.DataFrame({
        "Missing_Count": data.isna().sum(),
        "Missing_Percentage": (data.isna().mean() * 100).round(2)
    })
    missing.to_csv(OUTPUT_DIR / "missing_values.csv")
    print(missing.to_string())
    return missing


def detect_outliers(data):
    """Detect numerical outliers using the IQR method."""
    print("\n" + "=" * 65)
    print("3. OUTLIER DETECTION (IQR METHOD)")
    print("=" * 65)
    numeric = data.select_dtypes(include=np.number)
    rows = []
    for column in numeric.columns:
        values = numeric[column].dropna()
        if values.empty:
            continue
        q1 = values.quantile(0.25)
        q3 = values.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        count = int(((values < lower) | (values > upper)).sum())
        rows.append({
            "Column": column,
            "Lower_Bound": round(lower, 2),
            "Upper_Bound": round(upper, 2),
            "Outlier_Count": count
        })
    outliers = pd.DataFrame(rows)
    outliers.to_csv(OUTPUT_DIR / "outlier_analysis.csv", index=False)
    print(outliers.to_string(index=False))
    return outliers


def create_visualizations(data):
    """Create charts that help explain distributions and relationships."""
    print("\n" + "=" * 65)
    print("4. CREATING VISUALIZATIONS")
    print("=" * 65)

    # Distribution of final marks
    plt.figure(figsize=(9, 5))
    sns.histplot(data=data, x="Final_Score", bins=15, kde=True, color="#2878B5")
    plt.title("Distribution of Final Scores")
    plt.xlabel("Final Score")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "final_score_distribution.png", dpi=150)
    plt.close()

    # Average final score by department
    dept_scores = data.groupby("Department", as_index=False)["Final_Score"].mean()
    plt.figure(figsize=(8, 5))
    sns.barplot(data=dept_scores, x="Department", y="Final_Score", color="#36A2AE")
    plt.title("Average Final Score by Department")
    plt.xlabel("Department")
    plt.ylabel("Average Final Score")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "average_score_by_department.png", dpi=150)
    plt.close()

    # Attendance versus final score
    plt.figure(figsize=(8, 5))
    sns.scatterplot(
        data=data, x="Attendance_Percentage", y="Final_Score",
        hue="Result", alpha=0.75
    )
    plt.title("Attendance and Final Score Relationship")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Final Score")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "attendance_vs_final_score.png", dpi=150)
    plt.close()

    # Correlation heatmap
    numeric = data.select_dtypes(include=np.number)
    plt.figure(figsize=(9, 6))
    sns.heatmap(numeric.corr(), annot=True, cmap="Blues", fmt=".2f", linewidths=0.5)
    plt.title("Correlation Between Numerical Variables")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=150)
    plt.close()

    # Box plot for outlier exploration
    score_data = data[["Assignment_Score", "Midterm_Score", "Final_Score"]].melt(
        var_name="Assessment", value_name="Score"
    )
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=score_data, x="Assessment", y="Score", color="#91C4E8")
    plt.title("Score Distribution and Potential Outliers")
    plt.xlabel("Assessment")
    plt.ylabel("Score")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "score_boxplot.png", dpi=150)
    plt.close()

    print(f"Charts saved in: {OUTPUT_DIR}")


def create_summary_report(data, missing, outliers):
    """Write a concise report containing calculated findings."""
    total = len(data)
    pass_count = int((data["Result"] == "Pass").sum())
    needs_count = int((data["Result"] == "Needs Improvement").sum())
    pass_rate = (pass_count / total * 100) if total else 0
    avg_final = data["Final_Score"].mean()
    avg_attendance = data["Attendance_Percentage"].mean()
    dept_avg = data.groupby("Department")["Final_Score"].mean().dropna()
    best_dept = dept_avg.idxmax() if not dept_avg.empty else "Not available"
    best_avg = dept_avg.max() if not dept_avg.empty else float("nan")
    correlation = data[["Attendance_Percentage", "Final_Score"]].corr().iloc[0, 1]

    report = f"""EXPLORATORY DATA ANALYSIS REPORT
Student Performance Analysis
================================

Dataset note:
This is a synthetic demonstration dataset containing {total} student records.
It is not real company or institutional data.

1. DATASET OVERVIEW
- Total records: {total}
- Total columns: {data.shape[1]}
- Average final score: {avg_final:.2f}
- Average attendance: {avg_attendance:.2f}%

2. PERFORMANCE SUMMARY
- Students marked Pass: {pass_count}
- Students marked Needs Improvement: {needs_count}
- Pass rate: {pass_rate:.2f}%

3. DEPARTMENT COMPARISON
- Department with the highest average final score: {best_dept}
- Its average final score: {best_avg:.2f}

4. RELATIONSHIP ANALYSIS
- Correlation between attendance and final score: {correlation:.2f}
  A positive value indicates that higher attendance tends to be associated
  with higher final scores in this sample. Correlation does not prove causation.

5. DATA QUALITY AND OUTLIERS
- Total missing cells: {int(data.isna().sum().sum())}
- Numerical outlier counts are available in outlier_analysis.csv.
- Missing values are reported, not automatically filled or deleted.

6. CONCLUSION
The analysis summarizes student scores, attendance, department-level
performance, missing values, and potential outliers. These findings can help
identify areas for further investigation. Since the dataset is synthetic,
the results are for demonstration and should not be treated as real-world
institutional conclusions.

Generated files:
- descriptive_statistics.csv
- missing_values.csv
- outlier_analysis.csv
- final_score_distribution.png
- average_score_by_department.png
- attendance_vs_final_score.png
- correlation_heatmap.png
- score_boxplot.png
"""
    (OUTPUT_DIR / "EDA_Summary_Report.txt").write_text(report, encoding="utf-8")
    print("\n" + "=" * 65)
    print("5. BUSINESS QUESTIONS / KEY FINDINGS")
    print("=" * 65)
    print(f"Pass rate: {pass_rate:.2f}%")
    print(f"Average final score: {avg_final:.2f}")
    print(f"Highest average scoring department: {best_dept} ({best_avg:.2f})")
    print(f"Attendance/final score correlation: {correlation:.2f}")
    print(f"\nSummary report saved to: {OUTPUT_DIR / 'EDA_Summary_Report.txt'}")


def main():
    print("\nSTUDENT PERFORMANCE - EXPLORATORY DATA ANALYSIS")
    print("This project uses a synthetic sample dataset for demonstration.")
    data = load_data()
    descriptive_analysis(data)
    missing = missing_value_analysis(data)
    outliers = detect_outliers(data)
    create_visualizations(data)
    create_summary_report(data, missing, outliers)
    print("\nEDA completed successfully.")
    print(f"Open the '{OUTPUT_DIR.name}' folder to view the generated results.")


if __name__ == "__main__":
    main()
