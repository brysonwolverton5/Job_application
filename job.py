import csv
import os

FILE_NAME = "applications.csv"
HEADERS = ["Company", "Job Title", "Status", "Date Applied"]


def create_file_if_needed():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)


def add_application():
    company_name = input("Enter the company name: ").strip()
    job_title = input("Enter the job title: ").strip()
    status = input("Enter the application status: ").strip()
    date_applied = input("Enter the date applied: ").strip()

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([company_name, job_title, status, date_applied])

    print("Application was successfully saved!")


def view_application():
    create_file_if_needed()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for index, row in enumerate(reader, start=1):
            print(f"{index}. {row[0]} | {row[1]} | {row[2]} | {row[3]}")


def search_application():
    search_term = input("Enter company name to search for: ").strip().lower()

    create_file_if_needed()

    found = False

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if search_term in row[0].lower():
                print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")
                found = True

    if not found:
        print("No applications found.")


def update_applications():
    search_term = input("Enter company name to update: ").strip().lower()

    create_file_if_needed()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    headers = rows[0]
    applications = rows[1:]

    matches = []

    for index, row in enumerate(applications):
        if search_term in row[0].lower():
            matches.append((index, row))

    if not matches:
        print("No matching applications found.")
        return

    print("Matching applications:")
    for display_number, match in enumerate(matches, start=1):
        row = match[1]
        print(f"{display_number}. {row[0]} | {row[1]} | {row[2]} | {row[3]}")

    try:
        choice = int(input("Select application to update: "))
    except ValueError:
        print("Invalid input.")
        return

    if choice < 1 or choice > len(matches):
        print("Invalid selection.")
        return

    app_index = matches[choice - 1][0]

    new_status = input("Enter new status: ").strip()

    applications[app_index][2] = new_status

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(applications)

    print("Application updated.")


def delete_application():
    create_file_if_needed()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    headers = rows[0]
    applications = rows[1:]

    if not applications:
        print("No applications to delete.")
        return

    print("\nApplications:")
    for index, row in enumerate(applications, start=1):
        print(f"{index}. {row[0]} | {row[1]} | {row[2]} | {row[3]}")

    try:
        choice = int(input("Enter the number of the application to delete: "))
    except ValueError:
        print("Invalid input.")
        return

    if choice < 1 or choice > len(applications):
        print("Invalid application number.")
        return

    deleted_app = applications.pop(choice - 1)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(applications)

    print(f"Deleted: {deleted_app[0]} | {deleted_app[1]} | {deleted_app[2]} | {deleted_app[3]}")

def view_statistics():
    create_file_if_needed()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    applications = rows[1:]

    if not applications:
        print("No applications found.")
        return

    status_counts = {}

    for row in applications:
        status = row[2].strip().lower()

        if status in status_counts:
            status_counts[status] += 1
        else:
            status_counts[status] = 1

    print("\nApplication Statistics")
    print("----------------------")
    print(f"Total Applications: {len(applications)}")

    for status, count in status_counts.items():
        print(f"{status.title()}: {count}")


while True:
    create_file_if_needed()

    print("\n1. Add application")
    print("2. View applications")
    print("3. Search applications")
    print("4. Update application")
    print("5. Delete application")
    print("6. View statistics")
    print("7. Exit")

    try:
        selection = int(input("Enter number (1,2,3,4,5,6 or 7): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if selection not in [1, 2, 3, 4, 5, 6, 7]:
        print("Invalid input. Please enter 1, 2, 3, 4, 5, 6, or 7.")
        continue

    if selection == 1:
        add_application()
    elif selection == 2:
        view_application()
    elif selection == 3:
        search_application()
    elif selection == 4:
        update_applications()
    elif selection == 5:
        delete_application()
    elif selection == 6:
        view_statistics()
    elif selection == 7:
        print("Exiting the application tracker. Goodbye!")
        break