def student_details(name, usn, college, city):
    return (f"Name: {name}\n"
            f"USN: {usn}\n"
            f"College: {college}\n"
            f"City: {city}")


if __name__ == "__main__":
    name = input("Enter student name: ")
    usn = input("Enter USN: ")
    college = input("Enter college name: ")
    city = input("Enter city: ")

    print(student_details(name, usn, college, city))