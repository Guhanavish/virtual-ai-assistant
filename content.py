# content.py
# Stores quotes, jokes, and facts and picks one randomly (FR-06, FR-07, FR-08)
# ML concept analogy: basic recommendation logic from predefined categories

import random

QUOTES = [
    "Small progress every day adds up to big results.",
    "Done is better than perfect. Build it first, improve it later.",
    "Every expert was once a beginner.",
    "Don't watch the clock; do what it does. Keep going.",
    "Mistakes are proof that you are trying.",
    "Consistency beats intensity when learning something new."
]

JOKES = [
    "Why did the developer go broke? Because they used up all their cache.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why did the Python programmer wear glasses? Because they couldn't C#.",
    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
    "What is a programmer's favorite hangout place? Foo Bar.",
    "Why was the function sad? Because it had no arguments."
]

FACTS = [
    "Python was named after the comedy group Monty Python, not the snake.",
    "The first computer bug was an actual moth found inside a computer in 1947.",
    "Octopuses have three hearts and blue blood.",
    "Honey never spoils - 3,000-year-old honey found in Egypt is still edible.",
    "A bolt of lightning is about five times hotter than the surface of the sun.",
    "The first 1 GB hard drive in 1980 weighed more than 250 kg."
]


def get_random_quote():
    return random.choice(QUOTES)


def get_random_joke():
    return random.choice(JOKES)


def get_random_fact():
    return random.choice(FACTS)
