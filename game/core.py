"""
Core game logic for Hangman.

Provides the Game class that orchestrates gameplay.
"""

import logging
from pathlib import Path
from typing import Callable, Optional

from .state import GameState
from .words import get_random_entry

LOGGER = logging.getLogger(Path(__file__).stem)


class Game:
    """
    Orchestrates a Hangman game session.

    Manages game state and provides callbacks for UI updates.
    """

    def __init__(
        self,
        on_state_change: Optional[Callable[[GameState], None]] = None,
        on_win: Optional[Callable[[], None]] = None,
        on_lose: Optional[Callable[[], None]] = None,
        on_give_up: Optional[Callable[[], None]] = None,
        difficulty: str = "normal",
        category: str = None,
        show_hint: bool = True,
    ):
        """
        Initialize a new game.

        Args:
            on_state_change: Callback when game state changes.
            on_win: Callback when player wins.
            on_lose: Callback when player loses.
            on_give_up: Callback when player gives up.
            difficulty: Optional difficulty filter for words.
            category: Optional category filter for words.
            show_hint: Whether the selected word should include a hint.
        """
        self.logger = LOGGER.getChild("Game")
        self.on_state_change = on_state_change
        self.on_win = on_win
        self.on_lose = on_lose
        self.on_give_up = on_give_up
        self.difficulty = difficulty
        self.category = category
        self.show_hint = show_hint

        self._state: Optional[GameState] = None
        self._new_game()

    def _new_game(self) -> None:
        """Start a new game with a random word."""
        entry = get_random_entry(difficulty=self.difficulty, category=self.category)
        hint_text = ""
        if self.show_hint:
            hint_text = entry.random_hint()

        self._state = GameState(
            secret_word=entry.word,
            category=entry.category.title(),
            hint_text=hint_text,
        )
        self.logger.info(
            "New game started with word length %d and difficulty %s",
            len(entry.word),
            self.difficulty,
        )

    @property
    def state(self) -> GameState:
        """Get the current game state."""
        return self._state

    def guess(self, letter: str) -> bool:
        """
        Make a guess and update game state.

        Args:
            letter: The letter being guessed.

        Returns:
            True if the guess was correct, False otherwise.
        """
        if self._state.is_game_over:
            self.logger.warning("Guess attempted after game over")
            return False

        was_correct = self._state.guess(letter)
        self.logger.debug(
            "Guess '%s': %s (wrong: %d/%d)",
            letter,
            "correct" if was_correct else "wrong",
            self._state.wrong_guesses,
            self._state.max_wrong,
        )

        if self.on_state_change:
            self.on_state_change(self._state)

        if self._state.is_won and self.on_win:
            self.logger.info("Player won!")
            self.on_win()
        elif self._state.is_lost and self.on_lose:
            self.logger.info("Player lost. Word was: %s", self._state.secret_word)
            self.on_lose()

        return was_correct

    def new_game(
        self,
        difficulty: str = None,
        show_hint: bool = None,
        category: str = None,
    ) -> None:
        """
        Start a fresh game with optional updated settings.

        Args:
            difficulty: Optional difficulty override.
            show_hint: Optional hint preference override.
            category: Optional category override.
        """
        if difficulty is not None:
            self.difficulty = difficulty
        if show_hint is not None:
            self.show_hint = show_hint
        if category is not None:
            self.category = category

        self._new_game()
        if self.on_state_change:
            self.on_state_change(self._state)

    def give_up(self) -> None:
        """End the current game as a surrendered loss."""
        if self._state.is_game_over:
            self.logger.warning("Give up attempted after game over")
            return

        self._state.give_up()
        self.logger.info("Player gave up. Word was: %s", self._state.secret_word)

        if self.on_state_change:
            self.on_state_change(self._state)

        if self.on_give_up:
            self.on_give_up()
        elif self.on_lose:
            self.on_lose()

    def is_letter_guessed(self, letter: str) -> bool:
        """
        Check if a letter has already been guessed.

        Args:
            letter: The letter to check.

        Returns:
            True if the letter was already guessed.
        """
        return letter.upper() in self._state.guessed_letters
