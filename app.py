tasks = []

def see_menu():
    print("\n--- Task Planner")
    print("1. Add a Task")
    print("2. Show Task")
    print("3. Mark as Done")
    print("4. Delete Task")
    print("5. Exit")

def task_add():
    task = input("Enter Task: ")
    tasks.append({"task":task, "done":False})
    print(f"Task '{task}' added!")

def task_show():
    if not tasks:
        print("No task avalible!")
        return
    print("\nTasks:")
    for index, task in enumerate(tasks, start=1):
        status = "✅" if task["done"] else "❌"
        print(f"{index}. {task['task']} [{status}]")

def task_done():
    task_show()
    if not tasks:
        return
    try:
        index = int(input("Enter Task Number To Mark Done: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["done"] = True
            print("Marked as Done")
        else:
            print("Invalid Number")
    except ValueError:
        print("Please Enter a Valid Number")

def task_delete():
    task_show()
    if not tasks:
        return
    try:
        index = int(input("Enter a Task Number To Delete")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"Deleted Task: {removed['task']}")
        else:
            print("Invalid Number")
    except ValueError:
        print("Please Enter a Valid Number")

while True:
    see_menu()
    choice = input("Choose an Option (1-5): ")

    if choice == "1":
        task_add()
    elif choice == "2":
        task_show()
    elif choice == "3":
        task_done()
    elif choice == "4":
        task_delete()
    elif choice == "5":
        print("See You Again!")
        break
    else:
        print("Invalid Choice. Please Enter a Valid Number")