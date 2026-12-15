import os
import sys
import unittest

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.game import HangmanGame
from src.words import WORDS, pick_word


class TestWords(unittest.TestCase):
    def test_predefined_words_count(self):
        self.assertEqual(len(WORDS), 5)
        for word in WORDS:
            self.assertTrue(word.isalpha())

    def test_pick_word_returns_from_list(self):
        chosen = pick_word()
        self.assertIn(chosen, [w.lower() for w in WORDS])


class TestHangmanGame(unittest.TestCase):
    def test_initial_masked_word(self):
        game = HangmanGame(word="python")
        self.assertEqual(game.get_masked_word(), "_ _ _ _ _ _")
        self.assertEqual(game.remaining_attempts(), 6)

    def test_correct_guess_updates_mask(self):
        game = HangmanGame(word="python")
        status, _ = game.make_guess("p")
        self.assertEqual(status, "correct")
        self.assertEqual(game.get_masked_word(), "p _ _ _ _ _")
        self.assertEqual(game.wrong_guesses, 0)

    def test_wrong_guess_reduces_attempts(self):
        game = HangmanGame(word="python")
        status, _ = game.make_guess("z")
        self.assertEqual(status, "wrong")
        self.assertEqual(game.wrong_guesses, 1)
        self.assertEqual(game.remaining_attempts(), 5)

    def test_repeated_guess_does_not_penalize(self):
        game = HangmanGame(word="python")
        game.make_guess("z")
        status, _ = game.make_guess("z")
        self.assertEqual(status, "repeat")
        self.assertEqual(game.wrong_guesses, 1)

    def test_invalid_inputs(self):
        game = HangmanGame(word="python")
        for bad in ["", " ", "ab", "1", "@"]:
            status, _ = game.make_guess(bad)
            self.assertEqual(status, "invalid")
        self.assertEqual(game.wrong_guesses, 0)

    def test_win_condition(self):
        game = HangmanGame(word="cat")
        for ch in ["c", "a", "t"]:
            game.make_guess(ch)
        self.assertTrue(game.is_won())
        self.assertFalse(game.is_lost())
        self.assertTrue(game.is_over())

    def test_lose_condition_after_six_wrong_guesses(self):
        game = HangmanGame(word="cat")
        for ch in ["b", "d", "e", "f", "g", "h"]:
            game.make_guess(ch)
        self.assertTrue(game.is_lost())
        self.assertFalse(game.is_won())
        self.assertTrue(game.is_over())
        self.assertEqual(game.remaining_attempts(), 0)


if __name__ == "__main__":
    unittest.main()
