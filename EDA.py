import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset — raw string prevents \U, \s, \D being read as escape sequences
df = pd.read_csv(r"C:\Users\swaat\Downloads\student-mat.csv", sep=",")

# -----------------------------
# Histogram - Final Grade (G3)
# -----------------------------
plt.figure(figsize=(6, 4))
plt.hist(df["G3"], bins=10, color="steelblue", edgecolor="black")
plt.title("Final Grade (G3) Distribution")
plt.xlabel("Grade")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()

# -----------------------------
# Bar Chart - Gender (sex)
# -----------------------------
plt.figure(figsize=(6, 4))
sns.countplot(x="sex", data=df)
plt.title("Gender Distribution")
plt.xlabel("Gender (F = Female, M = Male)")
plt.tight_layout()
plt.show()

# -----------------------------
# Scatter Plot - G1 vs G3
# -----------------------------
plt.figure(figsize=(6, 4))
plt.scatter(df["G1"], df["G3"], alpha=0.5, color="coral")
plt.title("First Period Grade vs Final Grade")
plt.xlabel("G1 (First Period Grade)")
plt.ylabel("G3 (Final Grade)")
plt.tight_layout()
plt.show()

# -----------------------------
# Box Plot - Grade by Gender
# -----------------------------
plt.figure(figsize=(6, 4))
sns.boxplot(x="sex", y="G3", data=df)
plt.title("Final Grade by Gender")
plt.xlabel("Gender")
plt.ylabel("Final Grade (G3)")
plt.tight_layout()
plt.show()

# -----------------------------
# Correlation Heatmap
# -----------------------------
plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, fmt=".1f", cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()