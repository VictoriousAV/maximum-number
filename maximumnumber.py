number = float(input("ENTER THE FIRST NUMBER"))
num2 = float (input ("ENTER THE SECOND NUMBER "))
num3 = float(input("ENTER THE THIRD NUMBER "))

if number > num2 and number >num3:
    print (number,"is greater ")
elif num2 > num3:
    print(num2, "is greater")
else:
    print (num3,"is greater")
