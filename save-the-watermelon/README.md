# Save the Watermelon

## Project Description
Save the Watermelon is a terminal-based word guessing game made in Python. The player tries to guess a secret word one letter at a time before the watermelon runs out of slices. This project was made for CISC 179 and focuses on simple game logic, input validation, modules, and testing.

## Why This Project
The goal of this project is to practice building a small Python program using an organized structure instead of putting everything in one file. It also practices breaking a problem into functions, validating user input, and testing core logic.

## Features and Rules
- Randomly selects a secret word
- Shows a masked version of the word
- Player guesses one letter at a time
- Correct guesses reveal letters
- Wrong guesses remove one slice
- Duplicate guesses are not allowed
- Input must be a single alphabet letter
- Replay option after each round
- Loads words from `data/words.txt` with a fallback list if needed

## How to Run
From the project folder, use one of these commands:

```bash
python -m src.game
```

or

```bash
python src/game.py
```

## How to Test
Run the unit tests from the project folder:

```bash
python -m unittest tests/test_logic.py
```

or

```bash
python -m unittest discover
```

## Repository Structure
```text
save-the-watermelon/
├── README.md
├── LICENSE
├── .gitignore
├── src/
│   ├── game.py
│   ├── logic.py
│   ├── words.py
│   └── __init__.py
├── tests/
│   ├── test_logic.py
│   └── __init__.py
├── docs/
│   ├── design.md
│   ├── pseudocode.md
│   ├── test-plan.md
│   └── screenshots/
└── data/
    └── words.txt
```

## Known Issues / Limitations
- This game only accepts single-letter guesses.
- Phrases and spaces are not supported.
- The game is text-only and does not include graphics.
- The optional stretch goals like categories, hints, and scoreboard were not added.

## Credits
- Built for CISC 179 Python class
- Uses Python standard library only
