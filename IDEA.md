# HangmanGameApp

A Python/Flet-based e-ink friendly PWA for a classic word-based Hangman game designed for kids.

---

## Problem

Existing digital Hangman games are:
- Full of ads and in-app purchases
- Overly animated and not suitable for e-ink displays
- Often contain inappropriate word lists
- Require internet connectivity to play
- Not designed for children's cognitive development

---

## Solution

A clean, simple, e-ink optimized Progressive Web App built with Python and Flet that:
- Works entirely offline after first load
- Uses age-appropriate word lists curated for kids
- Renders beautifully on e-ink displays (high contrast, minimal animation)
- No ads, no tracking, no data collection
- Classic Hangman gameplay without gimmicks

---

## Technical Stack

- **Framework:** Flet (Python UI framework, builds to web/PWA)
- **Python:** 3.11+
- **Package Manager:** uv
- **PWA:** Built via `flet build web`
- **Assets:** PNG images for gallows stages

---

## Project Structure

```
kids-hangman-eink-flet/
├── .venv/
├── pyproject.toml
├── hangman.py            # Entry point – minimal
├── game/
│   ├── __init__.py
│   ├── core.py           # Pure game logic (no UI)
│   ├── words.py          # Word list + difficulty
│   └── state.py          # GameState dataclass
├── ui/
│   ├── __init__.py
│   ├── components.py     # Reusable controls (keyboard, word display, gallows)
│   └── theme.py          # E-ink friendly styles & constants
├── assets/
│   └── gallows/          # 0–7 .png files – black lines on white, thick strokes
│       ├── stage_0.png
│       ├── stage_1.png
│       └── ...
└── README.md
```

---

## E-ink Design Principles

1. **Colors:** Only black (#000000), white (#FFFFFF), or grey
2. **Line thickness:** Minimum 4–6 px
3. **Font sizes:** Min 18–24 pt for body, 32–48 pt for word display
4. **No anti-aliasing** on edges where possible (sharp pixels better)
5. **Bold/black fonts** preferred
6. **No colors, shadows, transparency, or gradients** (gradients in drawings OK)
7. **Vector-like drawing** preferred over detailed bitmaps
8. **Simple, centered layout** – many e-ink devices are 4–10" with slow refresh

---

## Core Features

1. **E-ink Optimized UI**
   - High contrast black/white design
   - No animations or transitions
   - Large, readable typography
   - Minimal screen refreshes

2. **Age-Appropriate Word Lists**
   - Multiple difficulty levels (easy, medium, hard)
   - Curated for children (ages 6-12)
   - Categories: Animals, Nature, Food, Vehicles, Space, body parts
   - No complex or obscure words

3. **Classic Gameplay**
   - Traditional Hangman rules (7 wrong guesses max)
   - Visual gallows with progressive stages
   - Letter keyboard showing used letters
   - Win/lose tracking per session

4. **PWA Features**
   - Works offline
   - Installable to home screen
   - No backend required

5. **Accessibility**
   - Touch-friendly for tablets/e-readers
   - Large tap targets (64x64px buttons)

---

## Development Principles

- **Code Style:** PEP 8 compliant, use `black` formatter
- **Docstrings:** Google-style or NumPy-style
- **Type Hints:** Add type hints everywhere reasonable
- **Modularity:** Separate game logic from presentation
- **Function Size:** Keep functions small and focused (<50 lines)
- **Single Responsibility:** One purpose per function
- **Constants:** Use `const` for values that don't change
- **Naming:** `snake_case` for variables/functions, `PascalCase` for classes

---

## Build Command (PWA)

```bash
uv run flet build web \
  --project-name "E-Ink Hangman" \
  --splash-color "#FFFFFF" \
  --pwa-theme-color "#000000" \
  --pwa-background-color "#FFFFFF"
```

---

## Assets Requirements

Prepare 8 PNG files (stage_0.png → stage_7.png) in `assets/gallows/`:
- Pure black thick lines (≥4–6 px) on transparent or white background
- Simple classic gallows + head, body, arms, legs
- Use tools like Inkscape / GIMP with 1-bit / threshold filter for crisp edges

---

## Future Enhancements

- Multiple player profiles
- Score persistence across sessions
- Hint system for younger players
- Custom word list import
- Sound toggle (off by default for e-ink)
- Dark mode (inverted colors for OLED devices)
- Multiplayer mode (pass-and-play)

---

**Project Name:** HangmanGameApp  
**Created:** 2026-03-22  
**Status:** Specification phase  
**Stack:** Python 3.11+ / Flet / uv
