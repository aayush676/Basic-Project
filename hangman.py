import random

stages = [
    '''
      +---+
      |   |
          |
          |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    '''
]

word_list = ["ayush", "nikita", "khushi"]
chosen_word = random.choice(word_list)
word_length = len(chosen_word)
lives = 6
display = "_" * word_length
print(display)

game_over = False

while not game_over:
    guess = input("Guess a letter: ").lower()
    new_display = ""
    for index, letter in enumerate(chosen_word):
        if letter == guess:
            new_display += letter
        else:
            new_display += display[index]
    display = new_display
    print(display)
    if guess not in chosen_word:
        lives -= 1
        print(stages[6 - lives])
        if lives == 0:
            game_over = True
            print("You lose! The word was:", chosen_word)
    if "_" not in display:
        game_over = True
        print("You win!")
