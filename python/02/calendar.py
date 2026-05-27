# ----------------------------
# Simple Calendar Reminder
# ----------------------------

# This program stores small reminders linked to specific dates.
# You can add, view, and remove reminders.

print("Welcome to the Simple Calendar Reminder!")

# Start with an empty dictionary to store reminders
reminders = {}

while True:
    print("\nWhat would you like to do?")
    print("1. Add a reminder")
    print("2. View all reminders")
    print("3. Remove a reminder")
    print("4. Quit")

    choice = input("Enter your choice (1-4): ")

    # Add a new reminder
    if choice == "1":
        date = input("Enter a date (YYYY-MM-DD): ")
        note = input("Enter the reminder: ")
        reminders[date] = note
        print(f"Reminder added for {date}: {note}")

    # View all reminders
    elif choice == "2":
        if not reminders:
            print("No reminders saved yet!")
        else:
            print("\nYour Reminders:")
            for date, note in reminders.items():
                print(f"{date}: {note}")

    # Remove a reminder
    elif choice == "3":
        date = input("Enter the date of the reminder to remove: ")
        if date in reminders:
            removed = reminders.pop(date)
            print(f"Removed reminder: {removed}")
        else:
            print("No reminder found for that date.")

    # Quit the program
    elif choice == "4":
        print("Goodbye! Have a great day!")
        break

    else:
        print("Invalid choice! Please enter 1–4.")
