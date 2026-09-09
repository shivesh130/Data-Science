import comput

number = int(input("Enter the number 1 to 3: "))

user = input("Enter (stone/paper/scizer): ").lower()

print("computer choice:",number)

computer = comput.computer_choice(number)

if user==computer:
    print("draw match")
elif ((user =='stone' and computer=="scizer") or (user =='paper' and computer=="stone") or (user =='scizer' and computer=="paper")):
    print("user won")
else:
    print("computer won")

