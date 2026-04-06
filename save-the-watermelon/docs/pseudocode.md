# Save the Watermelon - Pseudocode

## Main Idea
The game picks a random word, hides the letters, and lets the player guess one letter at a time. Wrong guesses remove slices. The player wins by revealing the whole word before slices run out.

## Main Game Loop
```text
FUNCTION main
    DISPLAY welcome message

    WHILE player wants to keep playing
        CALL play_one_game
        ask player if they want to play again
    END WHILE

    DISPLAY goodbye message
END FUNCTION
```

## Play One Game
```text
FUNCTION play_one_game
    secret_word <- choose random word
    guessed_letters <- empty set
    remaining_slices <- MAX_SLICES

    WHILE remaining_slices > 0 AND player has not won
        DISPLAY masked word
        DISPLAY guessed letters
        DISPLAY remaining slices

        guess <- prompt for guess

        IF guess is not valid
            DISPLAY error message
            CONTINUE
        END IF

        IF guess was already guessed
            DISPLAY already guessed message
            CONTINUE
        END IF

        ADD guess to guessed_letters

        IF guess is in secret_word
            DISPLAY correct guess message
        ELSE
            remaining_slices <- remaining_slices - 1
            DISPLAY wrong guess message
        END IF
    END WHILE

    IF player has won
        DISPLAY win message
    ELSE
        DISPLAY lose message
        DISPLAY secret word
    END IF
END FUNCTION
```

## Choose a Word
```text
FUNCTION choose_secret_word
    load words from file or fallback list
    choose one word randomly
    RETURN word
END FUNCTION
```

## Show the Masked Word
```text
FUNCTION get_masked_word(secret_word, guessed_letters)
    result <- empty list

    FOR each letter in secret_word
        IF letter is in guessed_letters
            ADD letter to result
        ELSE
            ADD underscore to result
        END IF
    END FOR

    RETURN letters joined with spaces
END FUNCTION
```

## Check for Win
```text
FUNCTION is_win(secret_word, guessed_letters)
    FOR each letter in secret_word
        IF letter is not in guessed_letters
            RETURN false
        END IF
    END FOR

    RETURN true
END FUNCTION
```

## Validate Input
```text
FUNCTION validate_guess(user_input)
    clean_input <- remove extra spaces and lowercase it

    IF length of clean_input is not 1
        RETURN invalid with message
    END IF

    IF clean_input is not a letter
        RETURN invalid with message
    END IF

    RETURN valid with cleaned letter
END FUNCTION
```

## Check for Repeated Guess
```text
FUNCTION is_repeat_guess(guess, guessed_letters)
    IF guess is in guessed_letters
        RETURN true
    ELSE
        RETURN false
    END IF
END FUNCTION
```

## Replay Flow
```text
FUNCTION ask_to_play_again
    LOOP forever
        answer <- ask user yes or no
        clean answer

        IF answer is y or yes
            RETURN true
        ELSE IF answer is n or no
            RETURN false
        ELSE
            DISPLAY invalid answer message
        END IF
    END LOOP
END FUNCTION
```

## Function Plan
- `main()`
  - starts the game and replay loop
- `play_one_game()`
  - runs one full round
- `choose_word()`
  - gets a random word
- `get_masked_word()`
  - builds the hidden word display
- `is_win()`
  - checks if all letters were guessed
- `validate_guess()`
  - checks if input is one letter only
- `is_repeat_guess()`
  - checks if a letter was already guessed
- `ask_to_play_again()`
  - asks the user if they want another round

## Input Validation Cases
- Empty input -> invalid
- More than one character -> invalid
- Number -> invalid
- Symbol -> invalid
- Single alphabet letter -> valid
- Same letter guessed again -> show repeat message

## Win/Lose Paths Covered
- Win path: all letters are guessed before slices reach 0
- Lose path: slices reach 0 before all letters are guessed
- Replay path: player can choose yes or no after game ends
