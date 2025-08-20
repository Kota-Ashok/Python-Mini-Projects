# todo.py
FILE = "tasks.txt"

def load_tasks():
    try:
        with open(FILE, "r") as f:
            return [line.strip() for line in f]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

tasks = load_tasks()

while True:
    print("\n--- To-Do App ---")
    print("1. View Tasks\n2. Add Task\n3. Delete Task\n4. Exit")
    choice = input("Choose an option: ")

    if choice == '4':
        save_tasks(tasks)
        print("Tasks saved. Goodbye!")
        break

    if choice == '1':
        if not tasks:
            print("No tasks yet!")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
    elif choice == '2':
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added!")
    elif choice == '3':
        try:
            task_num = int(input("Enter task number to delete: "))
            if 1 <= task_num <= len(tasks):
                tasks.pop(task_num - 1)
                print("Task deleted!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")
    else:
        print("Invalid choice!")
