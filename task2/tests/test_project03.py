from collections import Counter
import tempfile
import unittest
from pathlib import Path

from project03 import count_words, display_word_frequencies, play_guessing_game


class FixedRandom:
    def __init__(self, value: int) -> None:
        self.value = value

    def randint(self, _start: int, _stop: int) -> int:
        return self.value


class Project03Tests(unittest.TestCase):
    def test_invalid_inputs_do_not_count_as_attempts(self) -> None:
        guesses = iter(("not a number", "0", "24", "25"))
        output: list[str] = []

        score = play_guessing_game(
            input_fn=lambda _prompt: next(guesses),
            output_fn=output.append,
            rng=FixedRandom(25),
        )

        self.assertEqual(score, 900)
        self.assertIn("Correct! You got it in 2 attempt(s).", output)
        self.assertEqual(output[-1], "Score: 900")

    def test_word_frequencies_ignore_case_and_punctuation(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            text_file = Path(directory) / "sample.txt"
            text_file.write_text("Hello, hello! Don't stop; don't.", encoding="utf-8")

            frequencies = count_words(text_file)

        self.assertEqual(frequencies, {"hello": 2, "don't": 2, "stop": 1})

    def test_empty_frequencies_are_reported(self) -> None:
        output: list[str] = []

        display_word_frequencies(Counter(), output.append)

        self.assertEqual(output, ["No words found."])


if __name__ == "__main__":
    unittest.main()
