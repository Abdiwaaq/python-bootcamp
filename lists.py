import random
test_seed = int(input("Create a seed number: "))
random.seed(test_seed)
names_AsCSV = input("Give me everybody's names, separated by comma and sspace.")
names = names_AsCSV.split(", ")
number_of_People = len(names)
selected = random.randint(0,number_of_People-1)
print(f"{names[selected]} is going to pay today!")