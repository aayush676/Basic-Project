# 🏴‍☠️ TREASURE ISLAND GAME 🏴‍☠️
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
/______/______/______/______/____"=._o._; | ;_.-="o."____/______/______/______/_
*******************************************************************************
''')
print("🏝️ Welcome to Treasure Island.")
print("Your mission is to find the hidden treasure! 💰\n")

# First choice
choice1 = input("You're at a crossroad 🛤️. Where do you want to go? Type 'left' or 'right': ").lower()

if choice1 == "left":
    print("\nGreat choice! You've entered a serene forest with birds chirping 🌲🐦.\n")
    choice2 = input("You've come to a river. Do you want to 'swim' across or 'wait' for a boat? 🚣: ").lower()
    
    if choice2 == "wait":
        print("\nSmart move! After a while, a magical boat arrives and takes you safely across the river 🌊✨.\n")
        choice3 = input("You arrive at three mysterious doors: one red 🚪, one yellow 🚪, and one blue 🚪. Which one do you choose? Type 'red', 'yellow', or 'blue': ").lower()
        
        if choice3 == "red":
            print("\n🔥 The room bursts into flames as you open the red door. You're burned by fire. Game Over.")
        elif choice3 == "blue":
            print("\n🐅 You enter a dark room and suddenly wild beasts appear from the shadows. You’re eaten. Game Over.")
        elif choice3 == "yellow":
            print('''
🎉🎉🎉 Congratulations! 🎉🎉🎉
You found the treasure chest hidden under a golden glow! 💎💰🎁

      _.--.
    .'     '.
   /        o\\
  |    .-. 0 0|
  |   (   ) _ |
   \\  `-' (_)/
    `.__.-._.' 

YOU WIN!!!
            ''')
        else:
            print("\nYou chose a door that doesn't exist. A trapdoor opens and you fall. Game Over.")
    else:
        print("\n🐟 You decide to swim, but the river is home to angry trouts. They attack you! Game Over.")
else:
    print("\n😵 You took the right path and suddenly fell into a deep hole. Game Over.")

print("\nThanks for playing! Come back and try a different path next time! 🏴‍☠️✨")
