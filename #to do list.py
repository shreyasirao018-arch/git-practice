#to do list
import json
try:
     with open("tasks.json","r") as f:
          tasks=json.load(f)
except FileNotFoundError:
     tasks=[]
def save():
     with open("tasks.json","w") as f:
          json.dump(tasks,f)
while True:
    print("\n 1.add 2.view 3.done 4.delete 5.exit")
    try:
         choice=input("choose: ")
    except ValueError:
                 print("enter a valid number")
                 continue
    if choice=="1":
        task=input("enter task: ")
        tasks.append({"name":task,"done":False})
        save()
    elif choice=="2":
        if not tasks:
            print("no tasks yet")
        else:
                print(tasks[:],"\n")
    elif choice=="3":
         n=int(input("task number: "))
         if n>len(tasks) or n<=0:
               print("task number doesnt exist")
         else:
            tasks[n-1]["done"]=True
            save()
    elif choice=="4":
         n=int(input("task number: "))
         if n>len(tasks) or n<=0:
            print("task number doesnt exist")
         else:
            tasks.pop(n-1)
            save()
    elif choice=="5":
         break
    else:
         print("invalid choice")     