def task():
    tasks = [] ## empty list
    print("---------welcome to the Task Managerment App--------")

    total_task = int(input("Enter how many task you want to add = "))
    for i in range (1,total_task+1):
        task_name = input(f"Enter task {i} = ")
        tasks.append(task_name)

    print(f"today's task are\n{tasks}")

    while True:
        operation = int(input("Enter\n1-ADD\n2-UPDATE\n3-DELEATE\n4-VIEW\n5-EXIT/STOP"))

        if operation==1:
            add = input("Enter task you want to add = ")
            tasks.append(add)
            print(f"Task {add} has been sucessfully added.... ")

        elif operation==2:
            update_val = input("Enter the task name you want to update = ")
            if update_val in tasks:
                up = input("Enter new task = ")
                ind = tasks.index(update_val)
                tasks[ind] =up
                print(f"Updated task {up}")

        elif operation==3:
            del_vel = input("Which task you want to delete = ")
            if del_vel in tasks:
                ind = tasks.index(del_vel)
                del tasks[ind]
                print(f"Task {del_vel} has been deleted... ")

        elif operation== 4:
            print(f"Total tasks = {tasks}")

        elif operation == 5:
            print("closing the program....")
            break

        else:
            print("invalid input")


task()





