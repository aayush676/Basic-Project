import random
a = random.randint(1, 100)
score = 0
wrong_ans = 3

while wrong_ans > 0:
    guess_number = int(input('Guess the Number: '))
    
    if a == guess_number:
        score += 1
        print('!!YOU WON!!', "(Your final score is) =", score)
        break
    elif a > guess_number:
        wrong_ans -= 1
        if wrong_ans > 0:
            print('Hint: Choose a Greater Number, attempts left =', wrong_ans)
    elif a < guess_number:
        wrong_ans -= 1
        if wrong_ans > 0:
            print("Hint: Choose a Smaller Number, attempts left =", wrong_ans)
    
    print(f"Your final score is {score}")

if wrong_ans == 0 and a != guess_number:
    print(f"You lost! The correct number was {a}.")
