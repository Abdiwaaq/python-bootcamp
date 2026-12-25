print("Welcome to the rollercoaster ticket service")
height = int(input("What is your height in cm?\n"))
if height < 120:
    print("Sorry you have to grow taller to ride.")
else:
    age = int(input("What is your age?\n"))
    ticket = 0
    if age <= 12:
        ticket = 5
        print("Child tickets are 5$.")
    elif age <=18:
        ticket = 7
        print("youth tickets are 7$.")
    elif age >= 45 and age <=55:
       print("Everything is alright. Take a free ride on us") 
    else:
        ticket = 12
        print("Adult tickets are 12$.")
    wants_photo = input("Do you want to take photo? Y/N\n")
    if wants_photo == "Y":
        print(f"Your total bill is {ticket + 3}$")
    else:
        print(f"Your total bill is {ticket}$")