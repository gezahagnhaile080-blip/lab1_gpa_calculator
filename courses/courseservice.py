courses = []

def register_course():
    code = input("Enter course code: ")
    title = input("Enter course title: ")

    credit = int(input("Enter credit hour: "))

    courses.append({
        "code": code,
        "title": title,
        "credit": credit
    })

    print("Course registered successfully!")

def list_courses():
    print("\nCourses List:")
    for c in courses:
        print(f"{c['code']} - {c['title']} ({c['credit']} Cr)")
