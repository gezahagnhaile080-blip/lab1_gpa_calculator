from courses.courseservice import courses
from results.resultservice import results

grade_map = {
    "A": 4.0,
    "A-": 3.75,
    "B+": 3.5,
    "B": 3.0,
    "C+": 2.5,
    "C": 2.0,
    "D": 1.0,
    "F": 0.0
}

def calculate_gpa():
    sid = input("Enter student ID: ")
    total_credit = 0
    total_point = 0

    student_results = [r for r in results if r["id"] == sid]

    if not student_results:
        print("No results found for this student.")
        return

    for r in student_results:
        course = next((c for c in courses if c["code"] == r["code"]), None)

        if course is None:
            print(f"Course {r['code']} not found.")
            continue

        credit = course["credit"]
        grade = r["grade"]

        gp = grade_map.get(grade, None)
        if gp is None:
            print(f"Invalid grade {grade} for {r['code']}")
            continue

        total_credit += credit
        total_point += credit * gp

    if total_credit == 0:
        print("No valid credits found.")
        return

    gpa = total_point / total_credit

    print("\n--- GPA REPORT ---")
    print("Total Credit:", total_credit)
    print("GPA:", round(gpa, 2))
