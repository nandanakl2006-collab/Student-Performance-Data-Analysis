from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent

# Load dataset
df = pd.read_csv(BASE_DIR / "student_data.csv")

print("\n===== ORIGINAL DATASET =====")
print(df)

# Check missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Clean data
df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")
df["Attendance"] = pd.to_numeric(
    df["Attendance"], errors="coerce"
)

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].mean()
)

# Calculate statistics
average_marks = np.mean(df["Marks"])
highest_marks = np.max(df["Marks"])
lowest_marks = np.min(df["Marks"])

# Department analysis
department_average = (
    df.groupby("Department")["Marks"].mean()
)

print("\n===== ANALYSIS REPORT =====")
print("Total Students:", len(df))
print("Average Marks:", round(average_marks, 2))
print("Highest Marks:", highest_marks)
print("Lowest Marks:", lowest_marks)

print("\nDepartment-wise Average Marks:")
print(department_average)

# Save cleaned dataset
df.to_csv(BASE_DIR / "cleaned_student_data.csv", index=False)

# Save department report
department_average.to_csv(
    BASE_DIR / "analysis_report.csv",
    header=["Average_Marks"]
)

# Create chart
sns.set_theme(style="whitegrid")

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Department",
    y="Marks",
    errorbar=None
)

plt.title("Department-wise Student Performance")
plt.xlabel("Department")
plt.ylabel("Average Marks")

plt.tight_layout()
plt.savefig(BASE_DIR / "performance_chart.png")
plt.close()

# Generate text report
report = f"""
STUDENT PERFORMANCE ANALYSIS REPORT

Total Students: {len(df)}
Average Marks: {average_marks:.2f}
Highest Marks: {highest_marks:.2f}
Lowest Marks: {lowest_marks:.2f}

Department-wise Average Marks:

{department_average.to_string()}
"""

(BASE_DIR / "report.txt").write_text(
    report, encoding="utf-8"
)

print("\nAnalysis completed successfully!")