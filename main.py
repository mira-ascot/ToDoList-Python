class ToDoList:
    number_of_tasks = 0
    tasks = []

    def __init__(self, title, done=False):
        self.title = title
        self.done = done
        ToDoList.add_task(self)

    @classmethod
    def add_task(cls, task_obj):
        cls.tasks.append([cls.number_of_tasks+1,task_obj.title,task_obj.done])
        cls.increment_tasks()

    @classmethod
    def increment_tasks(cls):
        cls.number_of_tasks += 1

    @classmethod
    def decrement_tasks(cls):
        cls.number_of_tasks -= 1 

    @classmethod
    def print_tasks(cls):
        for task in cls.tasks:
            print(f"{task[0]}.{task[1]}, Done:{task[2]}")

    @classmethod
    def mark_as_done(cls,id):
        for task in cls.tasks:
            if(task[0]==id):
                task[2]=True
                break
        else:
            print("ID is not found")
    @classmethod
    def delete_task(cls,id):
        previous_length = len(cls.tasks)
        for i, task in enumerate(cls.tasks):
            if(task[0]==id):
                cls.tasks.pop(i)
                for j in range(i,len(cls.tasks)):
                    cls.tasks[j][0]-=1
                cls.decrement_tasks()
                break
        current_length = len(cls.tasks)
        if(current_length==previous_length):
            print("ID is not found")

def show_menu():
    print(f"1.Add Task\n2.View Tasks\n3.Mark task as done\n4.Delete task\n5.Save & Exit\n Please choose one of the previous options\n")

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
        task = ToDoList(title)
    elif choice == 2:
        ToDoList.print_tasks()
    elif choice ==3:
        id = int(input(f"Please enter the task's id\n"))
        ToDoList.mark_as_done(id)
    elif choice ==4:
        id = int(input(f"Please enter the task's id\n"))
        ToDoList.delete_task(id)
    else:
        break
