# Project 03: Number Guessing Game & Word Counter

Requires Python 3.10 or newer.

## Play the game

```text
python project03.py guess
```

The game chooses a number from 1 to 100. Invalid inputs do not count as guesses.
The score starts at 1,000 points and drops by 100 for each additional valid
guess, with a minimum score of 0.

## Count words in a text file

```text
python project03.py count path\to\text-file.txt
```

The counter reads UTF-8 text, treats words case-insensitively, and prints
frequencies from most common to least common. Ties are listed alphabetically.

## Run tests

```text
python -m unittest discover -s tests
```
