def add(L):
    task=input("Enter input task: ")
    if task!="break":
        L.append(task)

def view(L):
    print(L)

def remove(L):
    task=input("Enter input Task: ")
    if task not in L:
        print("Task not in list")
    else:
        L.remove(task)


L=[]
while 1:
    print("1.Add task")
    print("2.Remove Task")
    print("3.Show Tasks")
    print("4.Stop")
    print("\n\n")
    ch=input("Enter input key: ")
    if ch=="1":
        add(L)
    elif ch=="2":
        remove(L)
    elif ch=="3":
        view(L)
    elif ch=="4":
        break







































