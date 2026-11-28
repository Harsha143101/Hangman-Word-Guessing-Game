# Hangman Word Guessing Game

A beginner-friendly, console-based word guessing game developed using
Python.

## Project Description

In this game, the computer selects a secret English word at random. The
player guesses the word by entering one letter at a time. Correctly
guessed letters are revealed in their positions, while incorrect guesses
reduce the number of remaining attempts. The player has a maximum of six
incorrect guesses.

## Features

-   Random word selection from a predefined word list
-   Hidden-word display using underscores
-   Letter-by-letter guessing
-   Correct and incorrect guess detection
-   Tracking of guessed letters using a Python set
-   Prevention of repeated guesses
-   Input validation (one alphabetic character at a time)
-   Six incorrect attempts
-   ASCII Hangman stages
-   Win and game-over messages
-   Option to play again

## Technologies Used

-   **Programming language:** Python 3
-   **Code editor:** Visual Studio Code
-   **Python module:** `random` (standard library)

No external Python packages are required.

## Project Structure

``` text
Hangman-Game/
├── hangman.py
├── README.md
├── requirements.txt
├── Project_Report.pdf
└── screenshots/
    ├── 01_game_start.png
    ├── 02_correct_guess.png
    ├── 03_wrong_guess.png
    └── 04_game_won.png
```

## Requirements

-   Python 3 installed on your computer
-   Visual Studio Code or another Python editor (optional)

## How to Run

1.  Download or clone the project folder.
2.  Open the folder in Visual Studio Code.
3.  Open the integrated terminal.
4.  Run the following command:

``` bash
python hangman.py
```

5.  Enter one letter at a time when prompted.
6.  Continue guessing until you win or use all six incorrect attempts.

## How to Play

1.  The game randomly chooses a word.
2.  The word is displayed as underscores.
3.  Enter one alphabetic letter.
4.  If the letter is in the word, its position is revealed.
5.  If the letter is not in the word, one attempt is deducted and the
    Hangman drawing advances.
6.  Guess all letters before reaching six incorrect guesses to win.

## Python Concepts Demonstrated

  Concept             Usage
  ------------------- ----------------------------------------------------
  Lists               Store the available words and ASCII stages
  `random.choice()`   Select a random secret word
  Sets                Track correctly guessed letters without duplicates
  `for` loop          Build the masked word
  `while` loop        Repeat gameplay while attempts remain
  `if-else`           Check guesses and game conditions
  Functions           Organize the game logic
  `all()`             Check whether every letter has been guessed
  Input validation    Reject invalid or repeated entries

## Testing

The game should be tested with: - A correct letter - An incorrect
letter - A repeated letter - A number or symbol - A complete winning
sequence - Six incorrect guesses

## Future Enhancements

-   Add easy, medium, and hard difficulty levels.
-   Add word categories such as animals, sports, and technology.
-   Add hints and score tracking.
-   Load a larger word list from an external text file.
-   Develop a graphical user interface.

## Author

**KONEPALLI SAI HARSHA VARDHAN REDDY**\
B.Tech --- CSE (AI & ML)\
GITAM University

------------------------------------------------------------------------

*Python Mini Project --- Hangman Word Guessing Game*
