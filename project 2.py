# Simple To-Do List Application

tasks = []

def show_tasks():
    if not tasks:
        print("\n📋 No tasks in your list.\n")
        return
    print("\n===== Your To-Do List =====")
    for i, task in enumerate(tasks, start=1):
        status = "✅ Done" if task["completed"] else "❌ Not Done"
        print(f"{i}. [{status}] {task['title']} (Category: {task['category']}, Priority: {task['priority']})")
    print()

def add_task():
    title = input("Enter task title: ").strip()
    category = input("Enter category (Work/Personal/etc): ").strip()
    priority = input("Enter priority (High/Medium/Low): ").strip().capitalize()
    tasks.append({"title": title, "category": category, "priority": priority, "completed": False})
    print("Task added successfully!\n")

def edit_task():
    show_tasks()
    try:
        task_num = int(input("Enter task number to edit: "))
        if 1 <= task_num <= len(tasks):
            new_title = input("Enter new title (leave blank to keep current): ").strip()
            new_category = input("Enter new category (leave blank to keep current): ").strip()
            new_priority = input("Enter new priority (High/Medium/Low, leave blank to keep current): ").strip().capitalize()

            if new_title:
                tasks[task_num - 1]["title"] = new_title
            if new_category:
                tasks[task_num - 1]["category"] = new_category
            if new_priority:
                tasks[task_num - 1]["priority"] = new_priority
            print("Task updated successfully!\n")
        else:
            print("Invalid task number!\n")
    except ValueError:
        print("Please enter a valid number.\n")

def mark_complete():
    show_tasks()
    try:
        task_num = int(input("Enter task number to mark as complete: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["completed"] = True
            print("Task marked as complete!\n")
        else:
            print("Invalid task number!\n")
    except ValueError:
        print("Please enter a valid number.\n")

def delete_task():
    show_tasks()
    try:
        task_num = int(input("Enter task number to delete: "))
        if 1 <= task_num <= len(tasks):
            tasks.pop(task_num - 1)
            print("Task deleted successfully!\n")
        else:
            print("Invalid task number!\n")
    except ValueError:
        print("Please enter a valid number.\n")

def main():
    while True:
        print("===== TO-DO LIST MENU =====")
        print("1. View tasks")
        print("2. Add task")
        print("3. Edit task")
        print("4. Mark task as complete")
        print("5. Delete task")
        print("6. Exit")
        
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            show_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            edit_task()
        elif choice == "4":
            mark_complete()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            print("Exiting To-Do List. Goodbye! 👋")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
