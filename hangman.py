import random

words = ["python", "computer", "science", "programming", "developer"]

word = random.choice(words)
guessed_letters = []
attempts = 6

stages = [
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    """,
    """
     -----
     |   |
         |
         |
         |
         |
    """
]

print("WELCOME TO HANGMAN GAME!")

while attempts > 0:

    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts left:", attempts)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

    print(stages[attempts])

    if all(letter in guessed_letters for letter in word):
        print("Congratulations! You won!")
        print("The word was:", word)
        break

else:
    print("Game Over!")
    print("The correct word was:", word)
