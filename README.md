# Hangman Game (CodeAlpha Task 1)

A simple console-based Hangman game written in Python for the CodeAlpha Python Programming internship task.

## Features
- Picks a random word from a list of 5 predefined words
- Lets the player guess one letter at a time
- Allows up to 6 wrong guesses before game over
- Validates input so repeated or non-letter guesses do not cost an attempt

## Project Structure
```
CodeAlpha_HangmanGame/
├── docs/
│   └── project_workflow.md
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── game.py
│   └── words.py
├── tests/
│   ├── __init__.py
│   └── test_game.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## How to Run
From the `CodeAlpha_HangmanGame` folder:

```bash
python src/main.py
```

Or as a module:

```bash
python -m src.main
```

## Running Tests
```bash
python -m unittest discover -s tests -v
```
