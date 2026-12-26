import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student_data.csv")
print(df)
print(df.info())
print(df.isnull().sum())
print(df.describe())
df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)
print(df.select_dtypes(include="number").corr())

df.plot(x="Student", y="Average", kind="bar")
plt.title("Student Average Marks")
plt.tight_layout()
plt.savefig("bar_chart.png")
plt.close()

sns.boxplot(data=df[["Maths", "Science", "English"]])
plt.title("Marks Distribution")
plt.savefig("boxplot.png")
plt.close()

sns.heatmap(df.select_dtypes(include="number").corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png")
plt.close()
print("EDA completed successfully!")
