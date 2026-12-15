# Project Workflow

This document outlines how the Hangman game is organized and how each part runs.

## 1. Word Setup (`src/words.py`)
- Stores a small list of 5 predefined words (`WORDS`).
- `pick_word()` uses `random.choice` to select one word for each round.

## 2. Game Logic (`src/game.py`)
- `HangmanGame` tracks the target word, `guessed_letters`, `wrong_guesses`, and the limit of 6 wrong attempts.
- `make_guess()` cleans the user input, checks that it is a single letter, ignores repeated guesses, and updates either the revealed letters or the wrong guess count.
- `play_game()` runs the main `while` loop until the player either guesses all letters or uses all 6 attempts.

## 3. Entry Point (`src/main.py`)
- Calls `play_game()` and asks if the player wants to start another round.
- Catches `KeyboardInterrupt` and `EOFError` so exiting early stays clean.

## 4. Testing (`tests/test_game.py`)
- Uses `unittest` to verify word selection, masking, wrong guess counting, repeat/invalid input handling, and win/loss states.
