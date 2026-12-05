courses = {
    "AI": ["machine learning", "artificial intelligence", "robotics"],
    "Data Science": ["data analysis", "statistics", "python"],
    "Cyber Security": ["security", "networking", "ethical hacking"],
    "Web Development": ["html", "css", "javascript"]
}

interest = input("Enter your interests separated by commas: ").lower().split(",")

print("\nRecommended Elective Courses:")

found = False

for course, topics in courses.items():
    if any(topic in interest for topic in topics):
        print(course)
        found = True

if not found:
    print("No matching course found.")