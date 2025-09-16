# To-Do List Application (Command-Line)

tasks = []

def show_tasks():
    if not tasks:
        print("\nNo tasks found!\n")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, 1):
            status = "✔️ Done" if task['done'] else "❌ Not Done"
            print(f"{i}. {task['title']} [{status}]")
    print()

def add_task():
    title = input("Enter task: ")
    tasks.append({"title": title, "done": False})
    print("Task added successfully!\n")

def update_task():
    show_tasks()
    task_num = int(input("Enter task number to mark as done: "))
    if 0 < task_num <= len(tasks):
        tasks[task_num - 1]['done'] = True
        print("Task updated!\n")
    else:
        print("Invalid task number!\n")

def delete_task():
    show_tasks()
    task_num = int(input("Enter task number to delete: "))
    if 0 < task_num <= len(tasks):
        removed = tasks.pop(task_num - 1)
        print(f"Deleted task: {removed['title']}\n")
    else:
        print("Invalid task number!\n")

def main():
    while True:
        print("==== TO-DO LIST MENU ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task (Mark as Done)")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")

if __name__ == "__main__":
    main()
