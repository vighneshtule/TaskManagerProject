from task_manager_app.task import Task
from task_manager_app.file_handler import load_tasks, save_tasks
from task_manager_app.input_validator import validate_string_input, validate_numeric_input, validate_priority_input

def add_task(tasks):
    print("\n--- Add New Task ---")
    name = validate_string_input("Enter task name: ")
    if name is None:
        print("Task creation failed.")
        return
        
    desc = validate_string_input("Enter description: ", required=False)
    if desc is None:
        print("Task creation failed.")
        return
        
    priority = validate_priority_input("Enter priority (High/Medium/Low): ")
    if priority is None:
        print("Task creation failed.")
        return

    task = Task(name, desc, priority)
    tasks.append(task)
    if save_tasks(tasks):
        print(f"Task '{name}' added successfully!")
    else:
        # Fallback if file handling failed
        tasks.pop() 

def view_tasks(tasks):
    print("\n--- Your Current Tasks ---")
    if not tasks:
        print("No tasks found.")
        return
        
    for i, task in enumerate(tasks):
        print(f"{i + 1}. Name: {task.name} | Description: {task.description} | Priority: {task.priority}")

def update_task(tasks):
    print("\n--- Update/Delete Task ---")
    if not tasks:
        print("No tasks found.")
        return
        
    view_tasks(tasks)
    index = validate_numeric_input("Enter task number to update: ")
    if index is None:
        return
        
    if not (1 <= index <= len(tasks)):
        print("Invalid task number.")
        return

    task = tasks[index - 1]
    
    print("\nLeave blank to keep current value.")
    new_name = validate_string_input(f"Enter new name [{task.name}]: ", required=False)
    new_desc = validate_string_input(f"Enter new description [{task.description}]: ", required=False)
    new_priority = validate_priority_input(f"Enter new priority [{task.priority}]: ", required=False)
    
    # Store old properties safely
    old_name, old_desc, old_priority = task.name, task.description, task.priority
    
    # Update properties immediately
    if new_name:
        task.name = new_name
    if new_desc:
        task.description = new_desc
    if new_priority:
        task.priority = new_priority
        
    # Attempt save logic
    if save_tasks(tasks):
        print(f"Task '{task.name}' updated successfully!")
    else:
        # Revert immediately if we failed persisting to disk
        task.name, task.description, task.priority = old_name, old_desc, old_priority

def delete_task(tasks):
    print("\n--- Update/Delete Task ---")
    if not tasks:
        print("No tasks found.")
        return
        
    view_tasks(tasks)
    index = validate_numeric_input("Enter task number to delete: ")
    if index is None:
        return
        
    if not (1 <= index <= len(tasks)):
        print("Invalid task number.")
        return

    task = tasks[index - 1]
    choice = input(f"Are you sure you want to delete '{task.name}'? (y/n): ").strip().lower()
    
    if choice == 'y':
        del tasks[index - 1]
        if save_tasks(tasks):
            print(f"Task '{task.name}' deleted successfully!")
        else:
            # Revert data explicitly on error 
            tasks.insert(index - 1, task)
    else:
        print("Deletion cancelled.")

def main():
    print("Initializing Task Manager...")
    tasks = load_tasks()
    
    while True:
        print("\n--- Task Manager Application ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            update_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
