students = []

def register_student():
    sid = input("Enter Student ID: ")
    name = input("Enter student name: ")

    students.append({
        "id": sid,
        "name": name
    })

    print("Student registered successfully!")

def list_students():
    print("\nRegistered Students:")
    for s in students:
        print(f"{s['id']} - {s['name']}")
