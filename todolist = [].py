todolist = []
while True:
    print("""1. View to do list
2. Add new task
3. Complete a task
4. Exit""")
    option = int(input("What do you want to do? "))
    if option == 1:
        print(todolist)
    if option == 2:
        newtask = input("Write your new task's title: ")
        todolist.append(newtask)
    if option == 3:
        print(todolist)
        completedtask = input("Which task did you complete? ")
        todolist.remove(completedtask)
    if option == 4:
        break