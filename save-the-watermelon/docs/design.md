# Save the Watermelon - Design

## Problem Statement and Target Audience
Save the Watermelon is a terminal-based Python word guessing game where the player tries to guess a secret word one letter at a time before running out of slices. The target audience is beginner players and students who want a simple text-based game that is easy to understand and play.

## Game Rules
- The game randomly chooses one secret word from a word list.
- The word is shown as a masked version using underscores for letters not guessed yet.
- The player guesses one letter at a time.
- If the guessed letter is in the word, all matching letters are revealed.
- If the guessed letter is not in the word, the player loses one slice.
- The player cannot guess the same letter more than once.
- The input must be one alphabet letter only.
- The game ends when the player reveals the full word or runs out of slices.
- After the game ends, the player can choose to play again.

## Win and Lose Conditions
### Win
The player wins when every letter in the secret word has been revealed before the slices reach 0.

### Lose
The player loses when the slice counter reaches 0 before the whole word is guessed.

## Core Features (Must-Have)
- Randomly select a word
- Show masked word
- Accept letter guesses
- Reveal correct letters
- Remove slices for wrong guesses
- Check for win or loss
- Input validation
- Prevent duplicate guesses
- Replay option

## Stretch Goals (Nice-to-Have)
- ASCII art watermelon stages
- Difficulty levels
- Categories for words
- Hint system
- Scoreboard or win streak tracker
- Loading words from a text file

## Basic Game Flow
1. Start the game
2. Choose a random secret word
3. Set guessed letters to empty
4. Set remaining slices to the starting amount
5. Show the masked word and slices left
6. Ask the player for one letter
7. Validate the input
8. If the letter was already guessed, show a message and ask again
9. If the letter is correct, reveal it in the word
10. If the letter is wrong, subtract one slice
11. Check for win
12. Check for loss
13. If game is over, show result
14. Ask if the player wants to play again
15. If yes, restart; if no, end program

## Data Design
### Secret Word
The secret word will be stored as a string.

Example:
```python
secret_word = "apple"
```

### Guessed Letters
The guessed letters will be stored in a set so duplicates are easy to check.

Example:
```python
guessed_letters = {"a", "p", "e"}
```

### Remaining Slices
The number of slices left will be stored as an integer.

Example:
```python
remaining_slices = 5
```

### Masked Word
The masked word does not need to be stored permanently. It can be built when needed by checking which letters have been guessed.

Example display:
```python
a p p _ e
```

## Module and Function Responsibilities

### src/game.py
This file will control the main game loop. It will display messages, ask for user input, handle replay, and call helper functions from the other files.

Possible responsibilities:
- start the game
- run the main loop
- ask for guesses
- print win/lose messages
- ask to play again

### src/logic.py
This file will hold the main helper functions for the game rules and game state.

Possible responsibilities:
- create the masked word
- check if a guess is correct
- check if the player has won
- validate input
- update slices if needed

### src/words.py
This file will manage the words used in the game.

Possible responsibilities:
- store a built-in word list
- choose a random word
- optionally load words from a file later

## Scope
This project will focus on making a clean and working terminal game first. Extra features like ASCII art, categories, or a scoreboard are optional and will only be added if the basic version is finished and working correctly.
