tasks = []

def show_menu():
    print("\nTo-Do App")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Mark task as done")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            print("\nYour tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        if not tasks:
            print("No tasks to mark as done.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            task_number = int(input("Enter task number to remove: "))
            tasks.pop(task_number - 1)
            print("Task marked as done!")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
