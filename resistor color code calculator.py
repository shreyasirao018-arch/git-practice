#resistor color code calculator
choice1=input("1st color: ")
choice2=input("2nd color: ")
choice3=input("3rd color: ")
choice4=input("4th color:gold/silver")
tolerance={"gold":0.05, "silver":0.1 }
digit ={"black":0, "brown":1, "red":2, "orange":3, "yellow":4, "green":5, "blue":6, "violet":7, "grey":8, "white":9}
value = (digit[choice1]*10+digit[choice2])*(10**digit[choice3])
resistance= value+(tolerance[choice4]*value)
print(value)
print(resistance)

