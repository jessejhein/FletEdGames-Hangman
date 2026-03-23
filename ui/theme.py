"""
E-ink friendly theme and style constants for Hangman.

Optimized for black & white e-ink displays with high contrast,
thick lines, and large readable shapes.
"""

import flet as ft

COLORS = {
    "background": ft.Colors.WHITE,
    "text": ft.Colors.BLACK,
    "button_bg": ft.Colors.WHITE,
    "button_text": ft.Colors.BLACK,
    "border": ft.Colors.BLACK,
}

FONT_SIZES = {
    "title": 44,
    "word": 48,
    "message": 28,
    "button": 20,
}

WORD_STYLE = {
    "size": FONT_SIZES["word"],
    "weight": ft.FontWeight.BOLD,
    "letter_spacing": 4,
    "color": COLORS["text"],
}

BUTTON_SIZE = 64

EINK_BUTTON_STYLE = {
    "bgcolor": COLORS["button_bg"],
    "color": COLORS["button_text"],
}

EINK_THEME = ft.Theme(
    color_scheme_seed=ft.Colors.BLACK,
    visual_density=ft.VisualDensity.COMFORTABLE,
)
