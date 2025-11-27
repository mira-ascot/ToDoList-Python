from task import Task
class ToDoList:
    def __init__(self):
        self.tasks=[]

    def add_task(self, title):
        task = Task(title)
        self.tasks.append(task)

    def print_tasks(self):
        if len(self.tasks)==0:
            print("No tasks yet")
        else:
            for task in self.tasks:
                print(task)

    def find_task_by_id(self,id):
        for task in self.tasks:
            if(task.id==id):
                return task
        else:
            return None
    def mark_as_done(self,id):
        task =self.find_task_by_id(id)
        if task is not None:
            task.mark_as_done()
        else:
            print("ID is not found")

    def delete_task(self,id):
        task =self.find_task_by_id(id)
        if task is not None:
            self.tasks.remove(task)
        else:
            print("ID is not found")

def show_menu():
    print(f"1.Add Task\n2.View Tasks\n3.Mark task as done\n4.Delete task\n5.Save & Exit\n Please choose one of the previous options\n")

todo = ToDoList()
choice=0
while(choice!=5):
    show_menu()
    try:
        choice = int(input())
    except ValueError:
        print("Please enter a number from 1 to 5.")
        continue
    if choice == 1:
        title= input(f"Please enter the title\n")
        if(title.strip()==""):
            print("Please enter a valid title")
            continue
        todo.add_task(title)
    elif choice == 2:
        todo.print_tasks()
    elif choice ==3:
        try:
            id = int(input(f"Please enter the task's id\n"))
            todo.mark_as_done(id)
        except ValueError:
            print("Please enter a valid ID number")
    elif choice ==4:
        try:
            id = int(input(f"Please enter the task's id\n"))
            todo.delete_task(id)
        except ValueError:
            print("Please enter a valid ID number")
    elif choice == 5:
        break
    else:
        print("Please enter a number between 1 and 5")

