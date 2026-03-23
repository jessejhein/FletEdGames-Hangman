# HangmanGameApp

An e-ink friendly PWA for a classic word-based Hangman game designed for kids.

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

A clean, simple, e-ink optimized Progressive Web App that:
- Works entirely offline after first load
- Uses age-appropriate word lists curated for kids
- Renders beautifully on e-ink displays (high contrast, minimal animation)
- No ads, no tracking, no data collection
- Classic Hangman gameplay without gimmicks

---

## Core Features

1. **E-ink Optimized UI**
   - High contrast black/white design
   - No animations or transitions
   - Large, readable typography
   - Minimal screen refreshes (important for e-ink)

2. **Age-Appropriate Word Lists**
   - Multiple difficulty levels (easy, medium, hard)
   - Curated for children (ages 6-12)
   - Categories: Animals, Nature, Food, Vehicles, Space, body parts
   - No complex or obscure words

3. **Classic Gameplay**
   - Traditional Hangman rules
   - Visual gallows with 6 wrong guesses
   - Letter bank showing used letters
   - Win/lose tracking per session

4. **PWA Features**
   - Works offline
   - Installable to home screen
   - Local storage for game state
   - No backend required

5. **Accessibility**
   - Keyboard support (letter keys)
   - Touch-friendly for tablets/e-readers
   - Screen reader compatible
   - Large tap targets

---

## Technical Stack

- **Frontend:** Vanilla HTML5, CSS3, JavaScript (ES6+)
- **Styling:** CSS custom properties for theming
- **Storage:** LocalStorage for preferences and stats
- **PWA:** Service Worker, Web App Manifest
- **Icons:** SVG (scalable, e-ink friendly)

---

## E-ink Design Principles

1. **No animation** - E-ink has slow refresh rates
2. **High contrast** - Black text on white background only
3. **Minimal redraws** - Update only changed elements
4. **Large fonts** - Readable on lower DPI e-ink screens
5. **Simple shapes** - Avoid gradients, shadows, complex graphics
6. **Fast feedback** - Immediate response to input

---

## Project Structure

```
HangmanGameApp/
├── index.html          # Main game page
├── manifest.json       # PWA manifest
├── sw.js               # Service worker
├── css/
│   └── styles.css      # E-ink optimized styles
├── js/
│   ├── game.js         # Core game logic
│   ├── words.js        # Word lists by category/difficulty
│   └── ui.js           # UI rendering and interaction
├── assets/
│   └── icons/          # PWA icons (png/svg)
└── IDEA.md
```

---

## Development Principles

From `./openclaw-tools/language-specs/python-script.md`, adapted:

- **Code Clarity:** Write clean, self-documenting JavaScript
- **Modularity:** Separate game logic, UI, and data concerns
- **Documentation:** Every function >25 lines needs a docstring comment
- **Named Parameters:** Use object destructuring for functions with 2+ parameters
- **Error Handling:** Explicit error paths, no silent failures
- **Type Safety:** Use JSDoc comments for function signatures
- **DRY Principle:** No repeated code; extract shared utilities
- **Single Responsibility:** One purpose per function
- **Naming:** Descriptive variable and function names
- **Constants:** Use const for values that don't change
- **Logging:** Console logging for development, stripped for production

**Exceptions for web project (not Python scripts):**
- No shebang required
- No argparse/command-line concerns
- No flake8/autopep8 linting (use ESLint instead)
- No sys.exit return codes (browser environment)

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
