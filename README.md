# Hangman

A command-line word-guessing game written in Python. Pick a category, read the hint and guess the hidden word one letter at a time.

## About This Project

I'm a beginner, and I created this game to practise Python basics such as loops, conditions, lists and dictionaries. Suggestions and feedback are welcome!

## Features

- Four categories: Movies, Technology, Sports and Places
- A random word from the chosen category, with a hint
- Shows the number of letters in the word
- ASCII hangman drawing that grows with each wrong guess
- Warns you if you repeat a guess

## Requirements

- Python 3
- No external libraries (uses only the built-in `random` module)

## How to Run

```bash
python Hangman.py
```

## How to Play

1. Enter a number from 1 to 4 to choose a category:

   | Number | Category   |
   |--------|------------|
   | 1      | Movies     |
   | 2      | Technology |
   | 3      | Sports     |
   | 4      | Places     |

2. Read the hint and the number of letters.
3. Guess one letter at a time.
4. Guess every letter in the word to win.
5. After 5 wrong guesses you lose, and the word is revealed.

Movie titles are written without spaces (for example, `goodwillhunting`).

## Adding Words

Add a `"word": "hint"` pair to any category in the `words` dictionary. Use lowercase letters without spaces.
