from storage import load_tasks, save_tasks
from task import Task

def print_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        print(f"{task.id}. {task.title} - {task.description} - {task.priority} - {task.status}")

def get_task_by_id(tasks, id):
    for task in tasks:
        if task.id == id:
            return task
    return None

def main():
    tasks = load_tasks()
    while True:
        print("\nMenu:")
        print("1 - Show tasks")
        print("2 - Add task")
        print("3 - Delete task")
        print("4 - Mark as done")
        print("5 - Edit task")
        print("6 - Search tasks")
        print("7 - Sort tasks")
        print("8 - Exit")
        choice = input("Your choice: ")
        if choice == "1":
            print_tasks(tasks)
        elif choice == "2":
            title = input("Task title: ")
            description = input("Task description: ")
            priority = input("Priority (low/medium/high): ").lower()
            new_id = max([task.id for task in tasks], default=0) + 1
            task = Task(new_id, title, description, priority=priority)
            tasks.append(task)
            save_tasks(tasks)
            print("Task added.")
        elif choice == "3":
            try:
                id_ = int(input("Enter task ID to delete: "))
            except ValueError:
                print("ID must be a number.")
                continue
            task = get_task_by_id(tasks, id_)
            if not task:
                print("Task with this ID not found.")
                continue
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted.")
        elif choice == "4":
            try:
                id_ = int(input("Enter task ID to mark as done: "))
            except ValueError:
                print("ID must be a number.")
                continue
            task = get_task_by_id(tasks, id_)
            if not task:
                print("Task with this ID not found.")
                continue
            task.status = "done"
            save_tasks(tasks)
            print("Task marked as done.")
        elif choice == "5":
            try:
                id_ = int(input("Enter task ID to edit: "))
            except ValueError:
                print("ID must be a number.")
                continue
            task = get_task_by_id(tasks, id_)
            if not task:
                print("Task with this ID not found.")
                continue
            title = input(f"New title (leave blank to keep '{task.title}'): ")
            description = input(f"New description (leave blank to keep '{task.description}'): ")
            priority = input(f"New priority (leave blank to keep '{task.priority}'): ")
            if title:
                task.title = title
            if description:
                task.description = description
            if priority:
                task.priority = priority
            save_tasks(tasks)
            print("Task updated.")
        elif choice == "6":
            query = input("Enter search keyword: ").lower()
            found = [task for task in tasks if query in task.title.lower() or query in task.description.lower()]
            print_tasks(found)
        elif choice == "7":
            print("Sort by: 1 - ID, 2 - Title, 3 - Priority, 4 - Status")
            sort_choice = input("Your choice: ")
            if sort_choice == "1":
                tasks.sort(key=lambda t: t.id)
            elif sort_choice == "2":
                tasks.sort(key=lambda t: t.title.lower())
            elif sort_choice == "3":
                priority_order = {"high": 0, "medium": 1, "low": 2}
                tasks.sort(key=lambda t: priority_order.get(t.priority, 3))
            elif sort_choice == "4":
                tasks.sort(key=lambda t: t.status)
            else:
                print("Invalid sort option.")
                continue
            print("Tasks sorted.")
            print_tasks(tasks)
        elif choice == "8":
            print("Exiting.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()