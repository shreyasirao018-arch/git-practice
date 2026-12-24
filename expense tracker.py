#expense tracker
import csv
import json
from datetime import datetime

try:
    with open("expenses.json","r") as f:
        expenses=json.load(f)
except FileNotFoundError:
    expenses=[]

try:
    with open("budget.json","r") as f:
        budget=json.load(f)
except FileNotFoundError:
    budget=0

def save_budget():
    with open("budget.json","w") as f:
        json.dump(budget,f)

def save():
    with open("expenses.json","w") as f:
        json.dump(expenses,f)

def export_csv():
    with open("expenses.csv","w",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=["date","category","amount","note"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(expenses)
        print("exported to expenses.csv")

while True:
    print("\n 1.add 2.view all expenses  3.view total spent  4.view total by category  5. delete  6.exit  7. change monthly budget  8. export as csv file")
    choice=input("choose: ")

    if choice=="1":
        try:
            amount=float(input("amount: "))
        except ValueError:
            print("enter a valid number")
            continue
        category=input("category: ")
        note=input("note ")
        date=datetime.now().strftime("%d-%m-%Y")
        expenses.append({"amount": amount, "category": category, "note":note, "date":date})
        save()
        total=sum(e["amount"] for e in expenses)
        if budget>0 and total>budget:
            print("WARNING: you crossed your budget")

    elif choice=="2":
        if not expenses:
            print("no expenses yet")
        else:
            print(f"{expenses},\n")

    elif choice=="3":
        total=0
        for e in expenses:
            total+=e["amount"]
        print("total:",total)
        
    elif choice=="4":
        totals={}
        for e in expenses:
            totals[e["category"]]=totals.get(e["category"],0)+e["amount"]
        print(totals)

    elif choice=="5":
        n=int(input("expense no. "))
        if n>len(expenses) or n<=0:
            print("expense doesnt exist")
        else:
            expenses.pop(n-1)
            save()

    elif choice=="6":
        break

    elif choice=="7":
        try:
            budget=float(input("enter monthly budget:"))
        except ValueError:
            print("enter a valid number")
            continue
        save_budget()

    elif choice=="8":
        export_csv()
        
    else:
        print("invalid choice")

