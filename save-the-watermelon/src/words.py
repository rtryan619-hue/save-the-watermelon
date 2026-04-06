"""Word loading and random word selection for Save the Watermelon."""

import os
import random

FALLBACK_WORDS = [
    "watermelon",
    "apple",
    "banana",
    "orange",
    "grape",
    "cherry",
    "python",
    "module",
    "program",
    "school",
]


def load_words():
    """Load words from data/words.txt or return fallback words.

    Returns:
        list[str]: A list of lowercase words.
    """
    current_dir = os.path.dirname(__file__)
    project_root = os.path.dirname(current_dir)
    file_path = os.path.join(project_root, "data", "words.txt")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            words = []
            for line in file:
                word = line.strip().lower()
                if word.isalpha():
                    words.append(word)

            if words:
                return words
    except FileNotFoundError:
        pass

    return FALLBACK_WORDS[:]


def choose_word():
    """Choose and return one random word.

    Returns:
        str: The selected secret word.
    """
    return random.choice(load_words())
