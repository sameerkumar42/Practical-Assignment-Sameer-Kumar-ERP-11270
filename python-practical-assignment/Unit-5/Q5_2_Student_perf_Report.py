import pandas as pd
import matplotlib.pyplot as plt

# 1. Create student dataset
data = {
    "Name": ["Aman", "Rahul", "Priya", "Neha", "Ravi",
             "Simran", "Ankit", "Pooja", "Karan", "Sneha",
             "Vikas", "Riya", "Arjun", "Meena", "Rohit",
             "Kavya", "Nikhil", "Sana", "Ajay", "Tina"],

    "Math": [85, 70, 92, 60, 45, 78, 88, 95, 50, 72,
             81, 90, 65, 55, 76, 89, 68, 94, 58, 83],

    "Science": [80, 75, 90, 65, 40, 82, 85, 92, 55, 70,
                78, 88, 69, 60, 74, 91, 72, 96, 62, 85],

    "English": [75, 80, 88, 70, 50, 85, 90, 89, 60, 78,
                82, 92, 72, 65, 80, 86, 75, 93, 68, 88],

    "Computer": [90, 85, 95, 75, 55, 88, 92, 98, 65, 80,
                 87, 94, 78, 70, 82, 96, 76, 99, 72, 91],

    "Hindi": [80, 72, 85, 68, 48, 79, 86, 90, 58, 75,
              83, 89, 70, 62, 78, 88, 73, 92, 65, 84]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

# 2. Calculate total and percentage
subjects = ["Math", "Science", "English", "Computer", "Hindi"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# 3. Assign grades
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("\nFinal Student Report:")
print(df)

# 4. Subject averages
avg = df[subjects].mean()
print("\nSubject Averages:")
print(avg)

# 5. Grouped Bar Chart
plt.figure(figsize=(10, 6))

colors = ["blue", "green", "orange", "red", "purple"]
bars = plt.bar(avg.index, avg.values, color=colors)

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks Per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", alpha=0.3)
plt.legend(["Average Marks"])
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 6. Pie Chart - Grade Distribution
counts = df["Grade"].value_counts().sort_index()

plt.figure(figsize=(8, 8))

plt.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",
    explode=[0.1 if x == counts.max() else 0
             for x in counts],
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(counts.index, title="Grades")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 7. Histogram - Overall Percentage
plt.figure(figsize=(9, 6))

plt.hist(df["Percentage"], bins=8,
         color="skyblue", edgecolor="black",
         label="Students")

plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.savefig("histogram.png", dpi=300)
plt.show()

# 8. Save final report
df.to_csv("student_report.csv", index=False)

# 8. Save final report
df.to_csv("student_report.csv", index=False)

print("\nAll Charts and Report Saved Successfully!")
import matplotlib.pyplot as plt

# 1. Create student dataset
data = {
    "Name": ["Aman", "Rahul", "Priya", "Neha", "Ravi",
             "Simran", "Ankit", "Pooja", "Karan", "Sneha",
             "Vikas", "Riya", "Arjun", "Meena", "Rohit",
             "Kavya", "Nikhil", "Sana", "Ajay", "Tina"],

    "Math": [85, 70, 92, 60, 45, 78, 88, 95, 50, 72,
             81, 90, 65, 55, 76, 89, 68, 94, 58, 83],

    "Science": [80, 75, 90, 65, 40, 82, 85, 92, 55, 70,
                78, 88, 69, 60, 74, 91, 72, 96, 62, 85],

    "English": [75, 80, 88, 70, 50, 85, 90, 89, 60, 78,
                82, 92, 72, 65, 80, 86, 75, 93, 68, 88],

    "Computer": [90, 85, 95, 75, 55, 88, 92, 98, 65, 80,
                 87, 94, 78, 70, 82, 96, 76, 99, 72, 91],

    "Hindi": [80, 72, 85, 68, 48, 79, 86, 90, 58, 75,
              83, 89, 70, 62, 78, 88, 73, 92, 65, 84]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

# 2. Calculate total and percentage
subjects = ["Math", "Science", "English", "Computer", "Hindi"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

# 3. Assign grades
def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

print("\nFinal Student Report:")
print(df)

# 4. Subject averages
avg = df[subjects].mean()
print("\nSubject Averages:")
print(avg)

# 5. Grouped Bar Chart
plt.figure(figsize=(10, 6))

colors = ["blue", "green", "orange", "red", "purple"]
bars = plt.bar(avg.index, avg.values, color=colors)

plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks Per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", alpha=0.3)
plt.legend(["Average Marks"])
plt.tight_layout()
plt.savefig("bar_chart.png", dpi=300)
plt.show()

# 6. Pie Chart - Grade Distribution
counts = df["Grade"].value_counts().sort_index()

plt.figure(figsize=(8, 8))

plt.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",
    explode=[0.1 if x == counts.max() else 0
             for x in counts],
    startangle=90,
    shadow=True
)

plt.title("Student Grade Distribution")
plt.legend(counts.index, title="Grades")
plt.savefig("pie_chart.png", dpi=300)
plt.show()

# 7. Histogram - Overall Percentage
plt.figure(figsize=(9, 6))

plt.hist(df["Percentage"], bins=8,
         color="skyblue", edgecolor="black",
         label="Students")

plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.savefig("histogram.png", dpi=300)
plt.show()

# 8. Save final report
df.to_csv("student_report.csv", index=False)

print("\nAll Charts and Report Saved Successfully!")