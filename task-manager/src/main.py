from services.task_services import add_task,view_task,complete_task,delete_task

def main():
    while True:
        print("__Task Manager__")
        print("1.Add Task")
        print("2.View Task")
        print("3.Mark task as completed")
        print("4.Delete Task")
        print("5.Exit")

        choice=input("Enter the choice:")

        if choice=="1":
            add_task(input("Enter the title:"))
        elif choice=="2":
            view_task()
        elif choice=="3":
            complete_task(int(input("Enter the number:"))) 
        elif choice=="4":
            delete_task(int(input("Enter the number:")))
        elif choice=="5":
            break
        else:
            print("invalid choice")


main()                       

    



