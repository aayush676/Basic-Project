import random
user_choice=int(input("enter the choice,0 for rock,1 for paper,2 for sisscor"))
comp_choice=random.randint(0,2)
print("computer choice:",comp_choice)
if comp_choice==user_choice:
    print("DRAW")
elif comp_choice==0 and user_choice==2:
    print("OYU LOSE")
elif user_choice==0 and comp_choice==2:
    print("YOU WIN")
elif comp_choice>user_choice:
    print("YOU LOSE")
elif user_choice>comp_choice:
    print("YOU WIN")