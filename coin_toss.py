import random
test_seed = int(input("Create a seed number: "))
random.seed(test_seed)
toss = random.randint(0,1)
if toss == 0:
    print("Tails")
else:
    print("Heads")