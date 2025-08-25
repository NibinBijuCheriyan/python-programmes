todo_list = []
def show_tasks():
     if not todo_list:
         print("No tasks in the to-do list.")
     else:
         for i, task in enumerate(todo_list,1):
             print(f"{i}.{task}")
            
def add_task(task):
    todo_list.append(task)
    print(f'Task "{task}" added to the list.')
def remove_task(task_number):
    if 0 < task_number <= len(todo_list):
        removed_task = todo_list.pop(task_number - 1)
        print(f'Task "{removed_task}" removed from the list.')
    else:
        print("Invalid task number.")
while True:
    print("\nTo-Do List Manager")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Remove task")
    print("4. Exit")
    choice = input("Choose an option (1-4): ")
    if choice == '1':
        show_tasks()
    elif choice == '2':
        task = input("Enter the task to add: ")
        add_task(task)
    elif choice == '3':
        try:
            task_number = int(input("Enter the task number to remove: "))
            remove_task(task_number)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == '4':
        print("Exiting the To-Do List Manager.")
        break
    else:
        print("Invalid choice. Please choose a valid option.")