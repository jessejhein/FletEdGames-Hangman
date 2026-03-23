"""
Word list management for Hangman.

Provides age-appropriate word lists organized by category and difficulty.
"""

import random
from typing import List

WORDS_BY_CATEGORY = {
    "animals": {
        "easy": ["CAT", "DOG", "BIRD", "FISH", "BEAR", "FROG", "DUCK", "GOAT"],
        "medium": [
            "HORSE",
            "TIGER",
            "SHEEP",
            "MOUSE",
            "SNAKE",
            "WHALE",
            "EAGLE",
            "SHARK",
        ],
        "hard": [
            "ELEPHANT",
            "GIRAFFE",
            "PENGUIN",
            "DOLPHIN",
            "LEOPARD",
            "OCTOPUS",
            "BUFFALO",
            "GORILLA",
        ],
    },
    "nature": {
        "easy": ["TREE", "RAIN", "SNOW", "WIND", "LAKE", "STAR", "MOON", "SUN"],
        "medium": [
            "RIVER",
            "OCEAN",
            "CLOUD",
            "STORM",
            "BEACH",
            "FOREST",
            "DESERT",
            "ISLAND",
        ],
        "hard": [
            "VOLCANO",
            "WATERFALL",
            "MOUNTAIN",
            "RAINBOW",
            "GLACIER",
            "CANYON",
            "TORNADO",
            "AVALANCHE",
        ],
    },
    "food": {
        "easy": ["CAKE", "MILK", "EGG", "RICE", "SOUP", "BREAD", "FRUIT", "PIE"],
        "medium": [
            "PIZZA",
            "PASTA",
            "APPLE",
            "BANANA",
            "CHEESE",
            "COOKIE",
            "SALAD",
            "SANDWICH",
        ],
        "hard": [
            "SPAGHETTI",
            "CHOCOLATE",
            "STRAWBERRY",
            "PINEAPPLE",
            "BLUEBERRY",
            "HAMBURGER",
            "CROISSANT",
            "CLEMENTINE",
        ],
    },
    "vehicles": {
        "easy": ["CAR", "BUS", "BOAT", "BIKE", "TRAIN", "PLANE", "TRUCK", "SHIP"],
        "medium": [
            "ROCKET",
            "HELICOPTER",
            "SCOOTER",
            "BICYCLE",
            "AMBULANCE",
            "FERRY",
            "TAXI",
            "CANOE",
        ],
        "hard": [
            "MOTORCYCLE",
            "SUBMARINE",
            "LOCOMOTIVE",
            "FIRETRUCK",
            "AIRPLANE",
            "BATTLESHIP",
            "LIMOUSINE",
            "HELICOPTER",
        ],
    },
    "space": {
        "easy": ["STAR", "MOON", "SUN", "ORBIT", "MARS", "COMET", "RING", "SKY"],
        "medium": [
            "PLANET",
            "GALAXY",
            "ROCKET",
            "ASTEROID",
            "METEOR",
            "SATURN",
            "NEPTUNE",
            "JUPITER",
        ],
        "hard": [
            "SUPERNOVA",
            "TELESCOPE",
            "ASTRONAUT",
            "SATELLITE",
            "MERCURY",
            "PLUTO",
            "QUASAR",
            "NEBULA",
        ],
    },
    "body": {
        "easy": ["ARM", "LEG", "EYE", "EAR", "NOSE", "HAND", "FOOT", "HEAD"],
        "medium": [
            "KNEE",
            "ELBOW",
            "TOOTH",
            "TONGUE",
            "FINGER",
            "WRIST",
            "ANKLE",
            "THUMB",
        ],
        "hard": [
            "SKELETON",
            "MUSCLE",
            "SHOULDER",
            "FOREHEAD",
            "EYELASH",
            "SHEARTBEAT",
            "SPINE",
            "INTESTINE",
        ],
    },
}

DIFFICULTIES = ["easy", "medium", "hard"]
CATEGORIES = list(WORDS_BY_CATEGORY.keys())


def get_word_list(difficulty: str = None, category: str = None) -> List[str]:
    """
    Get a filtered word list.

    Args:
        difficulty: Optional difficulty filter ('easy', 'medium', 'hard').
        category: Optional category filter ('animals', 'nature', 'food', 'vehicles', 'space', 'body').

    Returns:
        List of words matching the filters.

    Raises:
        ValueError: If invalid difficulty or category is provided.
    """
    if difficulty and difficulty not in DIFFICULTIES:
        raise ValueError(
            f"Invalid difficulty: {difficulty}. Must be one of {DIFFICULTIES}"
        )
    if category and category not in CATEGORIES:
        raise ValueError(f"Invalid category: {category}. Must be one of {CATEGORIES}")

    words = []

    if category:
        if difficulty:
            words = WORDS_BY_CATEGORY[category][difficulty]
        else:
            for diff in DIFFICULTIES:
                words.extend(WORDS_BY_CATEGORY[category][diff])
    else:
        if difficulty:
            for cat in CATEGORIES:
                words.extend(WORDS_BY_CATEGORY[cat][difficulty])
        else:
            for cat in CATEGORIES:
                for diff in DIFFICULTIES:
                    words.extend(WORDS_BY_CATEGORY[cat][diff])

    return words


def get_random_word(difficulty: str = None, category: str = None) -> str:
    """
    Get a random word.

    Args:
        difficulty: Optional difficulty filter.
        category: Optional category filter.

    Returns:
        A random word matching the filters.
    """
    words = get_word_list(difficulty=difficulty, category=category)
    return random.choice(words)
