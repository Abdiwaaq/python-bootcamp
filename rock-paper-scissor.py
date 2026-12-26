import random

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

human_choice = input("What do you choose? Type 1 for Rock, 2 for paper and 3 for scissors.\n")

if human_choice == "1":
    human_choice = "rock"
    print(rock)
elif human_choice == "2":
    human_choice = "paper"
    print(paper)
elif human_choice == "3":
    human_choice = "scissors"
    print(scissors)
else:
    print("Input is invalid!")

computer_choice = ""
computerNumber = random.randint(1,3)
if computerNumber == 1:
    computer_choice = "rock"
    print("computer chose:")
    print(rock)
elif computerNumber == 2:
    computer_choice = "paper"
    print("computer chose:")
    print(paper)
else:
    computer_choice = "scissors"
    print("computer chose:")
    print(scissors)

if (computer_choice == "rock" and human_choice == "scissors") or (computer_choice == "scissors" and human_choice == "paper") or (computer_choice == "paper" and human_choice == "rock"):
    print("You lost!")
elif (computer_choice == "scissors" and human_choice == "rock") or (computer_choice == "paper" and human_choice == "scissors") or (computer_choice == "rock" and human_choice == "paper"):
    print("You won!")
elif computer_choice == human_choice:
    print("It's a draw.")
else:
    print("invalid input! You lost.")