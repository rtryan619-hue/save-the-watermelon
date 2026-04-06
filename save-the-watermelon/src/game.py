"""Main game file for Save the Watermelon."""

MAX_SLICES = 6

try:
    from .logic import get_masked_word, is_repeat_guess, is_win, validate_guess
    from .words import choose_word
except ImportError:
    from logic import get_masked_word, is_repeat_guess, is_win, validate_guess
    from words import choose_word


def display_intro():
    """Print the welcome message."""
    print("\nWelcome to Save the Watermelon!")
    print("Guess the secret word one letter at a time.")
    print("Do not let the watermelon run out of slices.\n")


def display_state(secret_word, guessed_letters, remaining_slices):
    """Print the current game state.

    Args:
        secret_word (str): The secret word.
        guessed_letters (set[str]): Letters already guessed.
        remaining_slices (int): Slices left before losing.
    """
    print("Word:", get_masked_word(secret_word, guessed_letters))

    if guessed_letters:
        print("Guessed letters:", " ".join(sorted(guessed_letters)))
    else:
        print("Guessed letters: none")

    print("Slices left:", remaining_slices)


def prompt_for_guess():
    """Ask the user for a letter and return a validated guess.

    Returns:
        str: A valid single-letter guess.
    """
    while True:
        user_input = input("Enter a letter: ")
        valid, result = validate_guess(user_input)

        if valid:
            return result

        print(result)


def ask_to_play_again():
    """Ask the user if they want to play again.

    Returns:
        bool: True if the user wants another game, otherwise False.
    """
    while True:
        answer = input("Play again? (y/n): ").strip().lower()

        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False

        print("Please enter y or n.")


def play_one_game():
    """Run one full round of the game."""
    secret_word = choose_word()
    guessed_letters = set()
    remaining_slices = MAX_SLICES

    while remaining_slices > 0 and not is_win(secret_word, guessed_letters):
        display_state(secret_word, guessed_letters, remaining_slices)
        guess = prompt_for_guess()

        if is_repeat_guess(guess, guessed_letters):
            print("You already guessed that letter.\n")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"Nice! {guess} is in the word.\n")
        else:
            remaining_slices -= 1
            print(f"Nope! {guess} is not in the word.\n")

    if is_win(secret_word, guessed_letters):
        print("You saved the watermelon!")
        print("The word was:", secret_word)
    else:
        print("Oh no! The watermelon got sliced.")
        print("The secret word was:", secret_word)


def main():
    """Start the game and handle replay."""
    display_intro()

    while True:
        play_one_game()

        if not ask_to_play_again():
            print("Thanks for playing Save the Watermelon!")
            break

        print()


if __name__ == "__main__":
    main()
