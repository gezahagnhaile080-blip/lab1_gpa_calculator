results = []

def register_result(student_id):
    from courses.courseservice import courses  # import here to avoid circular import

    print("\nEnter results for student:", student_id)

    for c in courses:
        grade = input(f"Enter grade for {c['code']} ({c['title']}): ")

        results.append({
            "id": student_id,
            "code": c["code"],
            "grade": grade.upper()
        })

def get_results_by_student(student_id):
    return [r for r in results if r["id"] == student_id]
