def length():
    print("1.km to miles  2.meter to feet  3.cm to inches")
    c=input("choose:")
    try:
        v=float(input("enter value: "))
    except ValueError:
        print("enter a valid number")
        return
    if c=="1":
        print(v,"km=",round(v*0.621371,2),"miles")
    elif c=="2":
        print(v,"m=",round(v*3.28084,2),"feet")
    elif c=="3":
        print(v,"cm=",round(v/2.54,2),"inches")
    else:
        print("invalid choice")

def temperature():
    print("1.celsius to fahreinheit  2.fahreinheit to celsius")
    c=input("choose:")
    try:
        v=float(input("enter value: "))
    except ValueError:
        print("enter a valid number")
        return
    if c=="1":
        print(v,"degree C=",round((v*9/5)+32,2),"degree F")
    elif c=="2":
        print(v,"degree F=",round((v-32)*5/9,2),"degree C")
    else:
        print("invalid choice")

def weight():
    print("1.kg to pounds  2.pounds to kg")
    c=input("choose:")
    try:
        v=float(input("enter value: "))
    except ValueError:
        print("enter a valid number")
        return
    if c=="1":
            print(v,"kg=",round(v*2.20462,2),"pounds")
    elif c=="2":
            print(v,"pounds=",round(v/2.20462,2),"kg")
    else:
            print("invalid choice")

def electronics():
    print("1.ohms to kilo-ohms  2.volts to milivolts")
    c=input("choose:")
    try:
        v=float(input("enter value: "))
    except ValueError:
        print("enter a valid number")
        return
    if c=="1":
        print(v,"ohms=",round(v/1000,2),"kilo-ohms")
    elif c=="2":
        print(v,"volts=",round(v*1000,2),"milivolts")
    else:
        print("invalid choice")

while True:
    print("\n 1.length  2.temperature  3.weight  4.exit  5.electronics")
    choice=input("choose: ")
    if choice=="1":
        length()
    elif choice=="2":
        temperature()
    elif choice=="3":
        weight()
    elif choice=="4":
        break
    elif choice=="5":
        electronics()
    else:
        print("not added yet")