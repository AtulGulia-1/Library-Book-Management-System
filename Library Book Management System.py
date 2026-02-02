import csv
import datetime

library = {}
students = {}
fine_per_day = 2
due_days = 14

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    library[book_id] = {"title": title, "available": True}
    print(f"Added book: {title}")

def remove_book():
    book_id = input("Enter Book ID to remove: ")
    if book_id in library:
        del library[book_id]
        print("Book removed.")
    else:
        print("Book not found.")

def issue_book():
    student_id = input("Enter Student ID: ")
    book_id = input("Enter Book ID to issue: ")
    if book_id not in library or not library[book_id]["available"]:
        print("Book not available.")
        return
    issue_date = datetime.date.today()
    students[student_id] = {
        "book_id": book_id,
        "issue_date": issue_date,
        "return_date": None
    }
    library[book_id]["available"] = False
    print(f"Issued book '{library[book_id]['title']}' to {student_id} on {issue_date}.")

def return_book():
    student_id = input("Enter Student ID: ")
    if student_id not in students or students[student_id]["return_date"] is not None:
        print("No book to return.")
        return
    return_date = datetime.date.today()
    students[student_id]["return_date"] = return_date
    book_id = students[student_id]["book_id"]
    library[book_id]["available"] = True
    issue_date = students[student_id]["issue_date"]
    delta = (return_date - issue_date).days
    fine = fine_per_day * max(0, delta - due_days)
    print(f"Book returned. Days taken: {delta}. Fine: ₹{fine}")

def show_books():
    print("\n--- Library Books ---")
    for book_id, info in library.items():
        status = "Available" if info["available"] else "Issued"
        print(f"{book_id}: {info['title']} - {status}")
    print()
 

#function to data to csv file
def load_from_csv():
    global library, students
    library = {}
    students = {}
    try:
        with open("/Users/atulgulia/Downloads/Python Internship/library_data.csv", "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                book_id = row["BookID"]
                title = row["Title"]
                available = row["Available"] == "True"
                library[book_id] = {"title": title, "available": available}
                if row["StudentID"]:
                    students[row["StudentID"]] = {
                        "book_id": book_id,
                        "issue_date": row["IssueDate"],
                        "return_date": row["ReturnDate"]
                    }
    except FileNotFoundError:
        print("No previous data found. Starting fresh.")

def menu():
    while True:
        print("\n--- Library Menu ---")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Show All Books")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            remove_book()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            show_books()
        elif choice == "6":
            print("Exiting system. Bye!")
            break
        else:
            print("Invalid choice. Try again.")


menu()