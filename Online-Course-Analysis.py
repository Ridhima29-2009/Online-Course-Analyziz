import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": [
        "Aman", "Riya", "Rahul", "Sneha",
        "Karan", "Pooja", "Neha", "Arjun"
    ],
    "Course": [
        "Python", "SQL", "Python", "Power BI",
        "Machine Learning", "SQL", "Python", "Power BI"
    ],
    "Platform": [
        "Udemy", "Coursera", "Udemy", "Coursera",
        "Udemy", "Coursera", "Udemy", "Coursera"
    ],
    "Fees": [
        3500, 4500, 3200, 5000,
        7000, 4200, 3800, 4800
    ],
    "Completion": [
        90, 75, 100, 80,
        60, 95, 85, 70
    ]
}

df = pd.DataFrame(data)

print("Online Course Analysis")
print(df)

print("\nHead")
print(df.head())

print("\nTail")
print(df.tail())

print("\nInfo")
df.info()

print("\nDescribe")
print(df.describe())

Highest_Fee = df["Fees"].max()
print("\nHighest Course Fee:", Highest_Fee)

Lowest_Fee = df["Fees"].min()
print("\nLowest Course Fee:", Lowest_Fee)

Student_Highest_Fee = df.loc[df["Fees"].idxmax()]
print("\nStudent with Highest Fee")
print(Student_Highest_Fee)

Student_Lowest_Fee = df.loc[df["Fees"].idxmin()]
print("\nStudent with Lowest Fee")
print(Student_Lowest_Fee)

High_Fee = df[df["Fees"] > 4000]
print("\nStudents with Fees > 4000")
print(High_Fee)

Python_Students = df[df["Course"] == "Python"]
print("\nPython Course Students")
print(Python_Students)

Total_Fees = df.groupby("Platform")["Fees"].sum()
print("\nPlatform Wise Total Fees")
print(Total_Fees)

Average_Fees = df.groupby("Course")["Fees"].mean()
print("\nCourse Wise Average Fees")
print(Average_Fees)

Total_Students = df["Course"].value_counts()
print("\nTotal Students in Each Course")
print(Total_Students)

print("\nUnique Platforms")
print(df["Platform"].unique())

print("\nNumber of Unique Platforms")
print(df["Platform"].nunique())

df = df.rename(columns={"Fees": "Course Fee"})

df.insert(1, "Student ID", [101,102,103,104,105,106,107,108])

df["Platform"] = df["Platform"].replace("Udemy", "Udemy Online")

df["Bonus"] = df["Course Fee"] * 0.10

df["Final Fee"] = df["Course Fee"] + df["Bonus"]

df["Percentage Contribution"] = (
    df["Final Fee"] / df["Final Fee"].sum()
) * 100

print("\nPercentage Contribution")
print(df[["Student", "Percentage Contribution"]])

df = df.sort_values("Final Fee", ascending=False)

print("\nSorted Data")
print(df)

Students = df[
    (df["Final Fee"] > 5000) &
    (df["Completion"] > 80)
]

print("\nStudents with Final Fee > 5000 AND Completion > 80")
print(Students)

plt.bar(df["Student"], df["Final Fee"])
plt.title("Student VS Final Fee")
plt.xlabel("Student")
plt.ylabel("Final Fee")
plt.show()

Total_Final_Fee = df.groupby("Course")["Final Fee"].sum()

plt.bar(Total_Final_Fee.index, Total_Final_Fee.values)
plt.title("Course VS Total Final Fee")
plt.xlabel("Course")
plt.ylabel("Final Fee")
plt.show()