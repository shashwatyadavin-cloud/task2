"""Number guessing game and text-file word counter."""

import argparse
from collections import Counter
import random
import re
from pathlib import Path
from typing import Callable, Iterable, Protocol


WORD_PATTERN = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*", re.UNICODE)
MAX_SCORE = 1000
SCORE_PENALTY = 100


class RandomSource(Protocol):
    def randint(self, start: int, stop: int) -> int: ...


def play_guessing_game(
    input_fn: Callable[[str], str] | None = None,
    output_fn: Callable[[str], object] = print,
    rng: RandomSource | None = None,
) -> int:
    """Play one round and return the score earned."""
    read_input = input if input_fn is None else input_fn
    random_source = random.Random() if rng is None else rng
    secret_number = random_source.randint(1, 100)
    attempts = 0

    output_fn("I'm thinking of a number from 1 to 100.")
    while True:
        raw_guess = read_input("Your guess: ")
        try:
            guess = int(raw_guess)
        except ValueError:
            output_fn("Please enter a whole number.")
            continue

        if not 1 <= guess <= 100:
            output_fn("Enter a number from 1 to 100.")
            continue

        attempts += 1
        if guess < secret_number:
            output_fn("Too low. Try again.")
        elif guess > secret_number:
            output_fn("Too high. Try again.")
        else:
            score = max(0, MAX_SCORE - SCORE_PENALTY * (attempts - 1))
            output_fn(f"Correct! You got it in {attempts} attempt(s).")
            output_fn(f"Score: {score}")
            return score


def count_words(file_path: str | Path) -> Counter[str]:
    """Read a UTF-8 text file and return case-insensitive word frequencies."""
    text = Path(file_path).read_text(encoding="utf-8")
    return Counter(word.casefold() for word in WORD_PATTERN.findall(text))


def display_word_frequencies(
    frequencies: Counter[str], output_fn: Callable[[str], object] = print
) -> None:
    if not frequencies:
        output_fn("No words found.")
        return

    output_fn("Word frequencies:")
    ordered_frequencies = sorted(
        frequencies.items(), key=lambda item: (-item[1], item[0])
    )
    for word, count in ordered_frequencies:
        output_fn(f"{word}: {count}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Play a number guessing game or count words in a text file."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("guess", help="play the number guessing game")
    count_parser = commands.add_parser("count", help="count words in a UTF-8 text file")
    count_parser.add_argument("file", type=Path, help="path to the text file")
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "guess":
        play_guessing_game()
        return 0

    try:
        frequencies = count_words(args.file)
    except (OSError, UnicodeError) as error:
        parser.error(f"cannot read {args.file}: {error}")
    display_word_frequencies(frequencies)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
