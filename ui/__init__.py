"""
UI module for Hangman.

Provides e-ink optimized visual components.
"""

from .theme import (
    COLORS,
    FONT_SIZES,
    CATEGORY_STYLE,
    HINT_STYLE,
    WORD_STYLE,
    BUTTON_SIZE,
    CONFETTI_CHARACTERS,
    CONFETTI_COLORS,
    EINK_BUTTON_STYLE,
    EINK_THEME,
)
from .components import (
    create_category_display,
    create_confetti_controls,
    create_give_up_button,
    create_hint_display,
    create_letter_keyboard,
    create_word_display,
    create_gallows_image,
    create_message_display,
    create_new_game_button,
)

__all__ = [
    "COLORS",
    "FONT_SIZES",
    "CATEGORY_STYLE",
    "HINT_STYLE",
    "WORD_STYLE",
    "BUTTON_SIZE",
    "CONFETTI_CHARACTERS",
    "CONFETTI_COLORS",
    "EINK_BUTTON_STYLE",
    "EINK_THEME",
    "create_category_display",
    "create_confetti_controls",
    "create_give_up_button",
    "create_hint_display",
    "create_letter_keyboard",
    "create_word_display",
    "create_gallows_image",
    "create_message_display",
    "create_new_game_button",
]
