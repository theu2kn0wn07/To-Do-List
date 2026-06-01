# To-Do List Application

tasks=[]
completed_tasks=[]

def show_menu():
    print("\n--- To-Do List ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. View Completed Tasks")
    print("5. Delete Task")
    print("6. Exit")

def add_task():
    task = input("Enter the task: ")
    tasks.append(task)
    print("Task added successfully!")

def view_tasks():
    if len(tasks) == 0:
        print("No tasks to display yet!")
    else:
        print("\n---Tasks---")
        for idx, task in enumerate(tasks, 1):
            print(f"{idx}. {task}")

def complete_task():
    view_tasks()
    if len(tasks) == 0:
        return
    try:
        task_num = int(input("Enter the task number to mark as completed: "))
        if 1 <= task_num <= len(tasks):
            completed_tasks.append(tasks.pop(task_num - 1))
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def view_completed_tasks():
    if len(completed_tasks) == 0:
        print("No completed tasks to display yet!")
    else:
        print("\n---Completed Tasks---")
        for idx, task in enumerate(completed_tasks, 1):
            print(f"{idx}. {task}")

def delete_task():
    view_tasks()
    if len(tasks) == 0:
        return
    try:
        task_num = int(input("Enter the task number to delete: "))
        if 1 <= task_num <= len(tasks):
            tasks.pop(task_num - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

while True:
    show_menu()
    choice = input("Choose an option (1-6): ")

    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':   
        complete_task()
    elif choice == '4':
        view_completed_tasks()
    elif choice == '5':
        delete_task()
    elif choice == '6':
        print("Exiting the application. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid option.")