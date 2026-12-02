from utils.logger import log

tasks=[]

def add_task(title):
    task={
        "title" : title,
        "completed" : False,
    }
    tasks.append(task)
    print("Task added successfully")

def view_task():
    if len(tasks)==0:
        print("No tasks available")
        return
    else:
        i=1
        for task in tasks:
            if task["completed"]:
                print(i,task["title"],"completed")
            else:
                print(i,task["title"],"pending")
            i=i+1   

def complete_task(num):
    if num > 0 and num <= len(tasks):
        tasks[num-1]["completed"]=True
        print("Task is completed")


def delete_task(n):
    if len(tasks)==0:
        print("No tasks available")
        return
    else:
        tasks.pop(n-1)
        print("Deleted successfully")









