"""
Game module for Hangman.

Contains core game logic, state management, and word lists.
"""

from .state import GameState
from .words import DIFFICULTIES, WordEntry, get_random_entry, get_random_word, get_word_entries, get_word_list
from .core import Game

__all__ = [
    "GameState",
    "Game",
    "DIFFICULTIES",
    "WordEntry",
    "get_random_entry",
    "get_random_word",
    "get_word_entries",
    "get_word_list",
]
