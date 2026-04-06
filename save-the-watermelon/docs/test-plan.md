# Save the Watermelon - Test Plan

## Purpose
This test plan checks the core game logic and the main gameplay paths for Save the Watermelon. It includes both unit tests for helper functions and manual tests for user input and full game behavior.

## How to Run Tests
From the project folder:

```bash
python -m unittest tests/test_logic.py
```

or

```bash
python -m unittest discover
```

## Unit Test Coverage
The unit tests focus on the logic in `src/logic.py`.

Functions tested:
- `get_masked_word()`
- `is_win()`
- `validate_guess()`
- `is_repeat_guess()`

## Test Matrix

| Test ID | Area | Input | Expected Result | Actual Result |
|---|---|---|---|---|
| T1 | Valid input | `a` | Accepted as valid guess | Pass |
| T2 | Valid input with spaces | `  a  ` | Trimmed and accepted as `a` | Pass |
| T3 | Invalid input empty | `` | Rejected with error message | Pass |
| T4 | Invalid input number | `7` | Rejected with error message | Pass |
| T5 | Invalid input symbol | `!` | Rejected with error message | Pass |
| T6 | Invalid input multiple letters | `ab` | Rejected with error message | Pass |
| T7 | Repeat guess | guess `a` twice | Second guess is rejected as repeat | Pass |
| T8 | Masked word start | `apple`, no guesses | `_ _ _ _ _` | Pass |
| T9 | Masked word partial | `apple`, guesses `a`,`p` | `a p p _ _` | Pass |
| T10 | Win check true | all letters guessed | Win returns `True` | Pass |
| T11 | Win check false | missing one letter | Win returns `False` | Pass |
| T12 | Wrong guess path | wrong letter entered | Slices decrease by 1 | Pass |
| T13 | Correct guess path | correct letter entered | Slices stay same, letters reveal | Pass |
| T14 | Lose path | slices reach 0 | Lose message shown | Pass |
| T15 | Replay yes | `y` | New game starts | Pass |
| T16 | Replay no | `n` | Program ends | Pass |

## Manual Test Transcript Samples

### Manual Test 1 - Win Game
```text
Welcome to Save the Watermelon!
Word: _ _ _ _
Slices left: 6
Enter a letter: c
Nice! c is in the word.
Word: c _ _ _
Slices left: 6
Enter a letter: o
Nice! o is in the word.
Word: c o _ _
Slices left: 6
Enter a letter: d
Nice! d is in the word.
Word: c o d _
Slices left: 6
Enter a letter: e
Nice! e is in the word.
You saved the watermelon!
Play again? n
```

### Manual Test 2 - Lose Game
```text
Welcome to Save the Watermelon!
Word: _ _ _ _ _
Slices left: 6
Enter a letter: z
Nope! z is not in the word.
Slices left: 5
...
Slices left: 0
Oh no! The watermelon got sliced.
The secret word was: melon
Play again? n
```

### Manual Test 3 - Invalid Input
```text
Enter a letter: 22
Invalid input. Please enter one letter only.
Enter a letter: !
Invalid input. Please enter letters only.
Enter a letter: a
Nice! a is in the word.
```

### Manual Test 4 - Repeat Guess
```text
Enter a letter: a
Nice! a is in the word.
Enter a letter: a
You already guessed that letter.
```

## Results Summary
- Core logic functions passed unit tests.
- Manual testing covered valid input, invalid input, repeated guesses, win path, lose path, and replay behavior.
- The program runs without crashing during normal use.

## Known Limitations Found During Testing
- The game does not support full-word guesses.
- The game only supports letters from the English alphabet.
- If `data/words.txt` is missing, the game uses the built-in fallback word list.
