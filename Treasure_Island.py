print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/________
*******************************************************************************
''')

print("Welcome to treasure Island!")
print("Your mission is to find the treasure.")
direction = input("You're at cross road. where do you want to go?" +' Type "left" or "right"\n').lower()

if direction == "left":
    lake = input("You come to a lake. There is an island in the middle of the lake." + ' Type "wait" to wait for a boat or "swim" to swim across.\n').lower()
    if lake =="wait":
        door = input("You arrived at the island unharmed. There is a house with 3 doors. One red, one yellow, one blue. Which one do you choose?\n").lower()
        if door =="yellow":
            print("Congratulation! You won the treasure!")
        else:
            print("Game over!")
    else:
        print("Game over! There are crocodiles in the river.")
else:
   print("Game over! That direction is occupied by gangs.") 

