def show_tasks():
    try:
        file = open("tasks.txt","r")
        tasks = file.readlines()

        if len(tasks)==0:
            print("No tasks")

        else:
            print("\nYour Tasks:")
            count = 1
            for task in tasks:
                print(count,"-",task.strip())
                count+=1

        file.close()

    except:
        print("No task file found")


def add_task():
    task = input("Enter task: ")

    file = open("tasks.txt","a")
    file.write(task+"\n")
    file.close()

    print("Task added")


def delete_task():

    file = open("tasks.txt","r")
    tasks = file.readlines()
    file.close()

    show_tasks()

    num = int(input("Enter task number to delete: "))

    if num<=len(tasks):

        tasks.pop(num-1)

        file = open("tasks.txt","w")

        for task in tasks:
            file.write(task)

        file.close()

        print("Task deleted")

    else:
        print("Invalid number")


while True:

    print("\n---- TO DO LIST ----")

    print("1 View Tasks")
    print("2 Add Task")
    print("3 Delete Task")
    print("4 Exit")

    choice = input("Enter choice: ")

    if choice=="1":
        show_tasks()

    elif choice=="2":
        add_task()

    elif choice=="3":
        delete_task()

    elif choice=="4":
        break

    else:
        print("Invalid choice")
