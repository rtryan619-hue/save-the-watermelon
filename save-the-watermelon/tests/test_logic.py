"""Unit tests for Save the Watermelon logic."""

import unittest

from src.logic import get_masked_word, is_repeat_guess, is_win, validate_guess


class TestLogic(unittest.TestCase):
    """Tests for helper functions in logic.py."""

    def test_get_masked_word_all_hidden(self):
        self.assertEqual(get_masked_word("apple", set()), "_ _ _ _ _")

    def test_get_masked_word_partial(self):
        guessed_letters = {"a", "p"}
        self.assertEqual(get_masked_word("apple", guessed_letters), "a p p _ _")

    def test_is_win_true(self):
        guessed_letters = {"a", "p", "l", "e"}
        self.assertTrue(is_win("apple", guessed_letters))

    def test_is_win_false(self):
        guessed_letters = {"a", "p", "l"}
        self.assertFalse(is_win("apple", guessed_letters))

    def test_validate_guess_valid(self):
        valid, result = validate_guess("a")
        self.assertTrue(valid)
        self.assertEqual(result, "a")

    def test_validate_guess_strips_spaces(self):
        valid, result = validate_guess("  B  ")
        self.assertTrue(valid)
        self.assertEqual(result, "b")

    def test_validate_guess_empty(self):
        valid, result = validate_guess("")
        self.assertFalse(valid)
        self.assertIn("one letter", result)

    def test_validate_guess_multiple_letters(self):
        valid, result = validate_guess("ab")
        self.assertFalse(valid)
        self.assertIn("one letter only", result)

    def test_validate_guess_number(self):
        valid, result = validate_guess("7")
        self.assertFalse(valid)
        self.assertIn("letters only", result)

    def test_is_repeat_guess_true(self):
        self.assertTrue(is_repeat_guess("a", {"a", "b"}))

    def test_is_repeat_guess_false(self):
        self.assertFalse(is_repeat_guess("z", {"a", "b"}))


if __name__ == "__main__":
    unittest.main()
