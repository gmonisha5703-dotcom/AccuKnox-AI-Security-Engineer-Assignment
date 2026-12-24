import requests
import matplotlib.pyplot as plt
url = "https://api.slingacademy.com/v1/sample-data/files/student-scores.json"

response = requests.get(url)
students = response.json()

print("Total Students:", len(students))
print(students[0].keys())
subjects = [
    "math_score",
    "history_score",
    "physics_score",
    "chemistry_score",
    "biology_score",
    "english_score",
    "geography_score"
]
averages = []

for subject in subjects:
    total = sum(student[subject] for student in students)
    average = total / len(students)
    averages.append(average)
    print(subject, "Average:", round(average, 2))
    labels = [subject.replace("_score", "").title() for subject in subjects]

plt.bar(labels, averages)
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.title("Average Student Scores")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()