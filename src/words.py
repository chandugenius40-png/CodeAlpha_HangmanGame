import random

WORDS = [
    "python",
    "coding",
    "laptop",
    "guitar",
    "planet",
]


def pick_word(word_list=None):
    # Pick a random word from the list and normalize to lowercase
    pool = word_list if word_list else WORDS
    return random.choice(pool).lower()
