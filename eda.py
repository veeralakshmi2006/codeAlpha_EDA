import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student-por.csv")

print(df.head())
print("\nShape of Dataset:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

#histogram
plt.figure(figsize=(8,5))
plt.hist(df["G3"], bins=10)
plt.title("Distribution of Final Exam Scores")
plt.xlabel("Final Score (G3)")
plt.ylabel("Number of Students")
plt.show()

#Box plot
plt.figure(figsize=(6,4))
sns.boxplot(y=df["G3"])
plt.title("Box Plot of Final Exam Scores")
plt.ylabel("Final Score (G3)")
plt.show()

#Correlation Heatmap
plt.figure(figsize=(12,8))

sns.heatmap(df.select_dtypes(include="number").corr(),
            annot=True,
            cmap="coolwarm")

plt.title("Correlation Heatmap")
plt.show()

#Count Plot).
print("\nGender Count:")

plt.figure(figsize=(6,4))
sns.countplot(x="sex", data=df)

plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Students")
plt.show()


#Study Time vs Final Exam Score
print("\nStudy Time vs Final Score:")

plt.figure(figsize=(8,5))
sns.boxplot(x="studytime", y="G3", data=df)

plt.title("Study Time vs Final Exam Score")
plt.xlabel("Study Time")
plt.ylabel("Final Score (G3)")
plt.show()

#Scatter Plot (G1 vs G3)
print("\nScatter Plot: G1 vs G3")

plt.figure(figsize=(8,5))
sns.scatterplot(x="G1", y="G3", data=df)

plt.title("G1 vs Final Exam Score (G3)")
plt.xlabel("G1 Score")
plt.ylabel("G3 Score")
plt.show()

#final step
print("\nEDA Completed Successfully!")
print("Summary:")
print("- No missing values found.")
print("- Final exam scores are mostly between 10 and 15.")
print("- Female students are more than male students.")
print("- Students with higher study time generally score better.")
print("- G1 and G3 have a strong positive relationship.")