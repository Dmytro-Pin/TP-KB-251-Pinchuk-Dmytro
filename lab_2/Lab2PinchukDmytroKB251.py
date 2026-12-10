import csv
from pathlib import Path
from sys import argv

# CSV column schema for student records
FIELDNAMES = ["name", "surname", "phone", "course"]


def sort_students(student_list):
    """Sort student records in-place by surname."""
    student_list.sort(key=lambda item: item["surname"].lower())
    return student_list


def load_students_from_csv(file_path):
    """Load students from a CSV file, creating an empty one with headers if missing."""
    path = Path(file_path)
    if not path.exists():
        save_students_to_csv(path, [])
        return []

    loaded = []
    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            loaded.append({
                "name": row["name"],
                "surname": row["surname"],
                "phone": row["phone"],
                "course": row["course"],
            })
    return loaded


def save_students_to_csv(file_path, student_list):
    """Write all student records to a CSV file using UTF-8 encoding."""
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(student_list)


def find_student_index_by_name(student_list, name):
    """Return the index of the first matching student by name, or -1 if not found."""
    for index, item in enumerate(student_list):
        if item["name"] == name:
            return index
    return -1


def add_student_record(student_list, name, surname, phone, course):
    """Append a new student record and keep the list sorted by surname."""
    student_list.append({
        "name": name,
        "surname": surname,
        "phone": phone,
        "course": course,
    })
    return sort_students(student_list)


def delete_student_by_name(student_list, name):
    """Delete a student record by name; return True if removed, False otherwise."""
    index = find_student_index_by_name(student_list, name)
    if index == -1:
        return False
    del student_list[index]
    return True


def printAllList(student_list):
    """Print all student records in a readable single-line format."""
    for item in student_list:
        print(
            f"Name: {item['name']} | Surname: {item['surname']} | "
            f"Phone: {item['phone']} | Course: {item['course']}"
        )


def addNewElement(student_list):
    """Prompt the user via CLI for student fields and add the record."""
    name = input("Please enter name: ")
    surname = input("Please enter surname: ")
    phone = input("Please enter phone: ")
    course = input("Please enter course: ")
    add_student_record(student_list, name, surname, phone, course)


def deleteElement(student_list):
    """Prompt for a student name via CLI and delete the matching record."""
    name = input("Please enter name to be deleted: ")
    if delete_student_by_name(student_list, name):
        print("Element was deleted")
    else:
        print("Element was not found")


def updateElement(student_list):
    """Replace an existing student record by removing it first and re-adding new data."""
    name = input("Please enter name to be updated: ")
    if not delete_student_by_name(student_list, name):
        print("Element was not found")
        return
    addNewElement(student_list)


def main():
    """Run the interactive CLI menu and persist changes to CSV on exit."""
    # Default to students.csv next to this script when no CLI argument is provided
    file_path = Path(__file__).resolve().parent / "students.csv"

    students = load_students_from_csv(file_path)
    sort_students(students)

    while True:
        choice = input(
            "\nA - Add | U - Update | D - Delete | P - Print | X - Exit: "
        ).strip()

        match choice:
            case "A" | "a":
                addNewElement(students)
                printAllList(students)
            case "U" | "u":
                updateElement(students)
                printAllList(students)
            case "D" | "d":
                deleteElement(students)
                printAllList(students)
            case "P" | "p":
                printAllList(students)
            case "X" | "x":
                # Save changes only when exiting via X
                save_students_to_csv(file_path, students)
                print("Exit()")
                break
            case _:
                print("Unknown command")


if __name__ == "__main__":
    main()