# ----------------------------
# Simple To-Do List Manager
# ----------------------------

# Start with an empty list of tasks
tasks = []

print("Welcome to the To-Do List Manager!")

# Main loop to keep the program running until the user chooses to quit
while True:
    print("\nWhat would you like to do?")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Quit")

    choice = input("Enter your choice (1-4): ")

    # View current tasks
    if choice == "1":
        print("\nYour current tasks:")
        if len(tasks) == 0:
            print("You have no tasks yet!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    # Add a new task
    elif choice == "2":
        new_task = input("Enter a new task: ")
        tasks.append(new_task)
        print(f"Task '{new_task}' added successfully!")

    # Remove a task by number
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove!")
        else:
            print("Which task would you like to remove?")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            try:
                remove_index = int(input("Enter task number: ")) - 1
                if 0 <= remove_index < len(tasks):
                    removed = tasks.pop(remove_index)
                    print(f"Removed task: {removed}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    # Quit the program
    elif choice == "4":
        print("\nGoodbye! Thanks for using the To-Do List Manager.")
        break

    else:
        print("Invalid choice! Please select 1–4.")
