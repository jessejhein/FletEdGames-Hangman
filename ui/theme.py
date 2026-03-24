"""
E-ink friendly theme and style constants for Hangman.

Optimized for black & white e-ink displays with high contrast,
thick lines, and large readable shapes.
"""

import flet as ft

COLORS = {
    "background": ft.Colors.WHITE,
    "loss_background": ft.Colors.GREY_200,
    "text": ft.Colors.BLACK,
    "button_bg": ft.Colors.WHITE,
    "button_text": ft.Colors.BLACK,
    "border": ft.Colors.BLACK,
}

CONFETTI_CHARACTERS = ("*", "+", ".", "o")
CONFETTI_COLORS = (
    ft.Colors.GREY_300,
    ft.Colors.GREY_500,
    ft.Colors.GREY_700,
    ft.Colors.BLACK,
)

FONT_SIZES = {
    "title": 44,
    "word": 48,
    "category": 40,
    "hint": 32,
    "message": 28,
    "button": 20,
}

WORD_STYLE = {
    "size": FONT_SIZES["word"],
    "weight": ft.FontWeight.BOLD,
    "color": COLORS["text"],
}

CATEGORY_STYLE = {
    "size": FONT_SIZES["category"],
    "weight": ft.FontWeight.W_500,
    "color": COLORS["text"],
}

HINT_STYLE = {
    "size": FONT_SIZES["hint"],
    "color": COLORS["text"],
}

BUTTON_SIZE = 40

EINK_BUTTON_STYLE = {
    "bgcolor": COLORS["button_bg"],
    "color": COLORS["button_text"],
}

EINK_THEME = ft.Theme(
    color_scheme_seed=ft.Colors.BLACK,
    visual_density=ft.VisualDensity.COMFORTABLE,
)
