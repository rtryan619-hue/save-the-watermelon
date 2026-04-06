"""Core logic functions for Save the Watermelon."""


def get_masked_word(secret_word, guessed_letters):
    """Return the secret word with unguessed letters replaced by underscores.

    Args:
        secret_word (str): The word the player is trying to guess.
        guessed_letters (set[str]): Letters the player has guessed.

    Returns:
        str: A spaced string such as "a _ p _ e".
    """
    masked_letters = []

    for letter in secret_word:
        if letter in guessed_letters:
            masked_letters.append(letter)
        else:
            masked_letters.append("_")

    return " ".join(masked_letters)


def is_win(secret_word, guessed_letters):
    """Check if all letters in the secret word have been guessed.

    Args:
        secret_word (str): The word the player is trying to guess.
        guessed_letters (set[str]): Letters the player has guessed.

    Returns:
        bool: True if every letter in the word was guessed, otherwise False.
    """
    for letter in secret_word:
        if letter not in guessed_letters:
            return False
    return True


def validate_guess(user_input):
    """Validate the player's input.

    Args:
        user_input (str): Raw input from the player.

    Returns:
        tuple[bool, str]: A pair containing whether the input is valid and
        either the cleaned guess or an error message.
    """
    guess = user_input.strip().lower()

    if len(guess) == 0:
        return False, "Invalid input. Please enter one letter."

    if len(guess) != 1:
        return False, "Invalid input. Please enter one letter only."

    if not guess.isalpha():
        return False, "Invalid input. Please enter letters only."

    return True, guess


def is_repeat_guess(guess, guessed_letters):
    """Check if a guess was already used.

    Args:
        guess (str): The cleaned guess.
        guessed_letters (set[str]): Letters the player has guessed.

    Returns:
        bool: True if the guess is already in guessed_letters.
    """
    return guess in guessed_letters
