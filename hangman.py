
import random

# 1. English Word List
words = [
    "PYTHON",
    "COMPUTER",
    "PROGRAMMING",
    "DEVELOPER",
    "KEYBOARD",
    "INTERNET",
    "SCIENCE",
    "TECHNOLOGY",
    "ENGINEERING",
    "HANGMAN"
]

# 2. ASCII Hangman Stages
stages = [
    """
       --------
       |      |
       |
       |
       |
       |
    """,
    """
       --------
       |      |
       |      O
       |
       |
       |
    """,
    """
       --------
       |      |
       |      O
       |      |
       |
       |
    """,
    """
       --------
       |      |
       |      O
       |     /|
       |
       |
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |
       |
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |     /
       |
    """,
    """
       --------
       |      |
       |      O
       |     /|\\
       |     / \\
       |
    """
]


# 3. Main Game Function
def play_hangman():

    secret_word = random.choice(words)

    guessed_letters = set()

    wrong_guesses = 0

    max_attempts = 6

    print("\n===================================")
    print("       HANGMAN WORD GAME")
    print("===================================")

    print("\nGuess the hidden word!")
    print("You have 6 incorrect attempts.")

    # 4. Main Game Loop
    while wrong_guesses < max_attempts:

        display_word = ""

        # Display Hidden Letters
        for letter in secret_word:

            if letter in guessed_letters:
                display_word += letter + " "

            else:
                display_word += "_ "

        print("\nWord:", display_word)

        print("Remaining Attempts:", max_attempts - wrong_guesses)

        print(stages[wrong_guesses])

        # 5. Winning Condition
        if all(letter in guessed_letters for letter in secret_word):

            print("\nCONGRATULATIONS! YOU WON!")
            print("The word was:", secret_word)

            break

        # 6. Player Input
        guess = input("Enter a letter: ").upper()

        # 7. Input Validation
        if len(guess) != 1 or not guess.isalpha():

            print("Please enter only one alphabet!")

            continue

        # 8. Check Duplicate Letters
        if guess in guessed_letters:

            print("You already guessed this letter!")

            continue

        # 9. Check Correct or Wrong Guess
        if guess in secret_word:

            guessed_letters.add(guess)

            print("Correct Guess!")

        else:

            wrong_guesses += 1

            print("Wrong Guess!")


    # 10. Losing Condition
    else:

        print(stages[wrong_guesses])

        print("\nGAME OVER!")

        print("The correct word was:", secret_word)


# 11. Play Again Option
while True:

    play_hangman()

    choice = input("\nDo you want to play again? (yes/no): ").lower()

    if choice != "yes":

        print("\nThanks for playing Hangman!")

        break
