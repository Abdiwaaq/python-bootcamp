print("Welcome to python pizza deliveries!")
size = input("what size do you want? S, M, L\n")
add_pepperoni = input("Do you want pepperoni? Y/N\n")
add_cheese = input("Do you want extra chesse? Y/N \n")
price = 0
if size == "S":
    price = 15
    if add_pepperoni =="Y":
        price +=2
elif size =="M":
    price = 20
    if add_pepperoni =="Y":
        price +=3
else:
     price = 25
     if add_pepperoni =="Y":
        price +=3
if add_cheese =="Y":
      price +=1

print(f"Your final bill is {price}$")
