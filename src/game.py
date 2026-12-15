try:
    from src.words import pick_word
except ImportError:
    from words import pick_word

MAX_WRONG_GUESSES = 6


class HangmanGame:
    def __init__(self, word=None, max_wrong=MAX_WRONG_GUESSES):
        self.word = (word or pick_word()).lower()
        self.max_wrong = max_wrong
        self.guessed_letters = []
        self.wrong_guesses = 0

    def get_masked_word(self):
        # Show guessed letters in place and underscores for remaining letters
        letters = []
        for ch in self.word:
            if ch in self.guessed_letters:
                letters.append(ch)
            else:
                letters.append("_")
        return " ".join(letters)

    def remaining_attempts(self):
        return self.max_wrong - self.wrong_guesses

    def is_won(self):
        for ch in self.word:
            if ch not in self.guessed_letters:
                return False
        return True

    def is_lost(self):
        return self.wrong_guesses >= self.max_wrong

    def is_over(self):
        return self.is_won() or self.is_lost()

    def make_guess(self, raw_input):
        letter = raw_input.strip().lower()

        if len(letter) != 1 or not letter.isalpha():
            return "invalid", "Please enter a single letter (a-z)."

        if letter in self.guessed_letters:
            return "repeat", f"You already tried '{letter}'. Pick another letter."

        self.guessed_letters.append(letter)

        if letter in self.word:
            return "correct", f"Nice! '{letter}' is in the word."
        else:
            self.wrong_guesses += 1
            return "wrong", f"Sorry, '{letter}' is not in the word."


def play_game():
    game = HangmanGame()

    print("Hangman Game")
    print(f"Guess the word one letter at a time. You have {game.max_wrong} wrong guesses.\n")

    while not game.is_over():
        print("Word:", game.get_masked_word())
        if game.guessed_letters:
            print("Guessed:", ", ".join(game.guessed_letters))
        else:
            print("Guessed: none")
        print(f"Attempts left: {game.remaining_attempts()}")

        user_guess = input("Enter a letter: ")
        _, message = game.make_guess(user_guess)
        print(message)
        print()

    if game.is_won():
        print(f"You won! The word was '{game.word}'.")
    else:
        print(f"Game over. The word was '{game.word}'.")
