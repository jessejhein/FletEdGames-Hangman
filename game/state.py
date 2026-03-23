"""
Game state management for Hangman.

Provides the GameState dataclass that tracks the current state of a game.
"""

from dataclasses import dataclass, field
from typing import Set


@dataclass
class GameState:
    """
    Represents the current state of a Hangman game.

    Tracks the secret word, guessed letters, and wrong guess count.
    Provides properties to check win/lose conditions and display word.
    """

    secret_word: str
    category: str = ""
    hint_text: str = ""
    guessed_letters: Set[str] = field(default_factory=set)
    wrong_guesses: int = 0
    max_wrong: int = 7
    gave_up: bool = False

    @property
    def display_word(self) -> str:
        """
        Return the word with unguessed letters as underscores.

        Returns:
            String with guessed letters revealed and others as underscores.
        """
        if self.is_lost:
            return " ".join(self.secret_word)

        return " ".join(
            c if c in self.guessed_letters else "_" for c in self.secret_word
        )

    @property
    def is_won(self) -> bool:
        """
        Check if the player has won.

        Returns:
            True if all letters have been guessed.
        """
        return all(c in self.guessed_letters for c in self.secret_word)

    @property
    def is_lost(self) -> bool:
        """
        Check if the player has lost.

        Returns:
            True if wrong guesses exceed maximum allowed.
        """
        return self.wrong_guesses >= self.max_wrong

    @property
    def is_game_over(self) -> bool:
        """
        Check if the game has ended.

        Returns:
            True if won or lost.
        """
        return self.is_won or self.is_lost

    def guess(self, letter: str) -> bool:
        """
        Process a letter guess.

        Args:
            letter: The letter being guessed (will be uppercased).

        Returns:
            True if letter was correct and new, False if already guessed or incorrect.
        """
        letter = letter.upper()
        if letter in self.guessed_letters:
            return False
        self.guessed_letters.add(letter)
        if letter in self.secret_word:
            return True
        self.wrong_guesses += 1
        return False

    def reset(self, new_word: str) -> None:
        """
        Reset the game with a new word.

        Args:
            new_word: The new secret word for the game.
        """
        self.secret_word = new_word.upper()
        self.category = ""
        self.hint_text = ""
        self.guessed_letters.clear()
        self.wrong_guesses = 0
        self.gave_up = False

    def give_up(self) -> None:
        """End the game immediately and reveal the word."""
        self.gave_up = True
        self.wrong_guesses = self.max_wrong
