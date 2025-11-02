def display_menu():
    print("\nTo-Do List Menu:")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

def show_tasks(tasks):
    if not tasks:
        print("No tasks in the list.")
    else:
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task}")

def main():
    tasks = []
    while True:
        display_menu()
        choice = input("Please select an option: ")
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            task = input("Enter the task: ")
            tasks.append(task)
            print("Task added.")
        elif choice == "3":
            show_tasks(tasks)
            task_num = int(input("Enter task number to remove: "))
            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"Removed: {removed}")
            else:
                print("Invalid task number.")
        elif choice == "4":
            print("Exiting To-Do List.")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
