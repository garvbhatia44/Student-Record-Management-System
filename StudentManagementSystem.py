# Student Record Management System

def bubble_sort(students, key):
    n = len(students)
    for i in range(n):
        for j in range(0, n-i-1):
            if students[j][key] > students[j+1][key]:
                students[j], students[j+1] = students[j+1], students[j]
    return students

def insertion_sort(students, key):
    for i in range(1, len(students)):
        temp = students[i]
        j = i - 1
        while j >= 0 and students[j][key] > temp[key]:
            students[j+1] = students[j]
            j -= 1
        students[j+1] = temp
    return students

def linear_search(students, key, value):
    for s in students:
        if s[key] == value:
            return s
    return None

def binary_search(students, key, value):
    low = 0
    high = len(students) - 1
    while low <= high:
        mid = (low + high) // 2
        if students[mid][key] == value:
            return students[mid]
        elif students[mid][key] < value:
            low = mid + 1
        else:
            high = mid - 1
    return None

def display_students(students):
    if not students:
        print("\nNo records found.")
        return
    print("\nRoll No\tName\tMarks")
    print("-" * 30)
    for s in students:
        print(f"{s['roll']}\t{s['name']}\t{s['marks']}")

# Main Menu
students = []

while True:
    print("\n==== Student Record Management System ====")
    print("1. Add Student Record")
    print("2. Display Records")
    print("3. Sort Records")
    print("4. Search Record")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == '1':
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))
        students.append({'roll': roll, 'name': name, 'marks': marks})
        print("Record added successfully!")

    elif choice == '2':
        display_students(students)

    elif choice == '3':
        if not students:
            print("No records to sort.")
            continue
        print("\nSort by:\n1. Roll No\n2. Marks")
        key_choice = input("Enter choice: ")
        key = 'roll' if key_choice == '1' else 'marks'
        algo_choice = input("Choose Algorithm (1. Bubble Sort / 2. Insertion Sort): ")
        if algo_choice == '1':
            students = bubble_sort(students, key)
        else:
            students = insertion_sort(students, key)
        print("Records sorted successfully!")

    elif choice == '4':
        if not students:
            print("No records to search.")
            continue
        print("\nSearch by:\n1. Roll No\n2. Name")
        key_choice = input("Enter choice: ")
        key = 'roll' if key_choice == '1' else 'name'
        value = int(input("Enter Roll No: ")) if key == 'roll' else input("Enter Name: ")
        algo_choice = input("Choose Algorithm (1. Linear Search / 2. Binary Search): ")

        if algo_choice == '1':
            result = linear_search(students, key, value)
        else:
            # Binary search needs sorted data
            students = bubble_sort(students, key)
            result = binary_search(students, key, value)

        if result:
            print("\nRecord Found:")
            print(result)
        else:
            print("Record not found.")

    elif choice == '5':
        print("Exiting program... Goodbye!")
        break

    else:
        print("Invalid choice! Try again.")
