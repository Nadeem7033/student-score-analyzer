
import json
def load_students():
    with open("students.json", "r") as file:
        return json.load(file)
def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
def add_student(students):
    name = input("Enter student name: ")
    score = float(input("Enter score: "))
    
    students.append({"name": name, "score": score})
    print("Student added.")
def show_stats(students):
    if not students:
        print("No student data found.")
        return

    scores = [s["score"] for s in students]

    print(f"Average Score: {sum(scores)/len(scores):.2f}")
    print(f"Highest Score: {max(scores)}")
    print(f"Lowest Score: {min(scores)}")
def main():
    students = load_students()

    while True:
        print("\n--- Student Score Analyzer ---")
        print("1. Add Student")
        print("2. Show Statistics")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student(students)
            save_students(students)
        elif choice == "2":
            show_stats(students)
        elif choice == "3":
            save_students(students)
            break
        else:
            print("Invalid choice. Try again.")

main()
def list_students(students):
    if not students:
        print("No students found.")
        return

    print("\n--- Student List ---")
    for s in students:
        print(f"{s['name']} - {s['score']}")
4. List All Students
elif choice == "4":
    list_students(students)

