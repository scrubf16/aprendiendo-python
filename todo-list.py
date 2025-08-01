tasks = []

while True:
    print("\n1. Add task")
    print("2. Show tasks")
    print("3. Remove task")
    print("4. Exit")

    option = input("Choose an option: ")

    if option == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task",task, "added.")           

    elif option == "2":
       
        if not tasks:
            print("No tasks available.")
        else:
            print("Tasks:") 
            for task_number, task in enumerate(tasks, start=1):
                print(task_number, task) 

    elif option == "3":
       
        if not tasks:
            print("No tasks to remove.")        
        else:
            task_number = int(input("Enter the task number to remove: "))
            if 1 <= task_number <= len(tasks):
                removed_task = tasks.pop(task_number - 1)
                print("Removed task:", removed_task)    
            else:
                print("Invalid task number.")   

    elif option == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option.")