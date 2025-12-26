# Online Course Enrollment Trend Analysis
# Minor Project - 1 (Pandas)

# Step 1: Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

# Step 2: Create dataset
data = {
    "Course_Name": [
        "Python Basics",
        "Data Science",
        "Web Development",
        "Digital Marketing",
        "Python Basics",
        "Data Science"
    ],
    "Category": [
        "Programming",
        "Programming",
        "Programming",
        "Marketing",
        "Programming",
        "Programming"
    ],
    "Enrollments": [450, 600, 520, 400, 480, 650],
    "Month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar"]
}

# Step 3: Convert dictionary to DataFrame
df = pd.DataFrame(data)

# Step 4: Display dataset
print("Dataset:\n")
print(df)

# Step 5: Check basic information
print("\nDataset Information:")
print(df.info())

# Step 6: Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 7: Total enrollment per course
course_total = df.groupby("Course_Name")["Enrollments"].sum()
print("\nTotal Enrollment per Course:")
print(course_total)

# Step 8: Identify popular courses
popular_courses = course_total.sort_values(ascending=False)
print("\nPopular Courses:")
print(popular_courses)

# Step 9: Monthly enrollment trend
monthly_trend = df.groupby("Month")["Enrollments"].sum()
print("\nMonthly Enrollment Trend:")
print(monthly_trend)

# Step 10: Bar chart - Popular courses
plt.figure()
popular_courses.plot(kind="bar")
plt.title("Popular Online Courses")
plt.xlabel("Course Name")
plt.ylabel("Total Enrollments")
plt.show()

# Step 11: Bar chart - Monthly enrollment trend
plt.figure()
monthly_trend.plot(kind="bar")
plt.title("Monthly Enrollment Trend")
plt.xlabel("Month")
plt.ylabel("Enrollments")
plt.show()

# Step 12: Simple dashboard
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
popular_courses.plot(kind="bar")
plt.title("Course Popularity")

plt.subplot(1, 2, 2)
monthly_trend.plot(kind="bar")
plt.title("Monthly Enrollment Trend")

plt.tight_layout()
plt.show()
