from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks
)

def main():
    """Main function to run the task management system."""
    print("\n" + "="*40)
    print("   TASK MANAGEMENT SYSTEM")
    print("="*40)
    
    while True:
        print("\n--- Main Menu ---")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            print("\n--- Add New Task ---")
            try:
                title = input("Enter task title: ").strip()
                description = input("Enter task description: ").strip()
                due_date = input("Enter due date (YYYY-MM-DD): ").strip()
                add_task(title, description, due_date)
            except KeyboardInterrupt:
                print("\nOperation cancelled.")
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "2":
            print("\n--- Mark Task as Complete ---")
            try:
                if len(tasks) == 0:
                    print("No tasks available.")
                else:
                    view_pending_tasks(tasks)
                    index_str = input("Enter task number to mark complete: ").strip()
                    if index_str:
                        mark_task_as_complete(int(index_str), tasks)
            except ValueError:
                print("Error: Please enter a valid number.")
            except KeyboardInterrupt:
                print("\nOperation cancelled.")
            except Exception as e:
                print(f"Error: {e}")

        elif choice == "3":
            print("\n--- Pending Tasks ---")
            view_pending_tasks(tasks)

        elif choice == "4":
            print("\n--- Task Progress ---")
            progress = calculate_progress(tasks)
            if len(tasks) == 0:
                print("No tasks created yet.")
            else:
                print(f"Progress: {progress:.1f}%")

        elif choice == "5":
            print("\nThank you for using Task Management System. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()