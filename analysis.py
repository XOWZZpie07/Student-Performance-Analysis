import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/StudentsPerformance.csv")

print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

# Average scores
avg_scores = df[["math score", "reading score", "writing score"]].mean()

print("\nAverage Scores:")
print(avg_scores)

# Create graph
plt.figure(figsize=(6,4))
avg_scores.plot(kind="bar")
plt.title("Average Student Scores")
plt.ylabel("Score")
plt.tight_layout()

plt.savefig("charts/average_scores.png")

print("\nChart saved successfully in charts folder!")
# Gender-wise analysis

gender_avg = df.groupby("gender")[["math score", "reading score", "writing score"]].mean()

print("\nGender Wise Average Scores:")
print(gender_avg)

plt.figure(figsize=(8,5))
gender_avg.plot(kind="bar")
plt.title("Gender Wise Performance")
plt.ylabel("Average Score")
plt.tight_layout()

plt.savefig("charts/gender_performance.png")

print("Gender performance chart saved!")
# Best Subject Analysis

best_subject = avg_scores.idxmax()
best_score = avg_scores.max()

print("\nBest Performing Subject:")
print(f"{best_subject} with average score {best_score:.2f}")
# Subject Comparison Chart

plt.figure(figsize=(6,4))

avg_scores.plot(kind="bar")

plt.title("Subject Performance Comparison")
plt.ylabel("Average Score")
plt.tight_layout()

plt.savefig("charts/subject_comparison.png")

print("Subject comparison chart saved!")
# Student Distribution Pie Chart

gender_count = df["gender"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    gender_count,
    labels=gender_count.index,
    autopct="%1.1f%%"
)

plt.title("Student Gender Distribution")

plt.savefig("charts/gender_distribution.png")

print("Gender distribution pie chart saved!")
# Correlation Analysis

correlation = df[["math score", "reading score", "writing score"]].corr()

print("\nCorrelation Matrix:")
print(correlation)