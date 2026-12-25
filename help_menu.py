# help_menu.py
# Prints all supported commands using a dictionary (FR-10)

COMMANDS = {
    "time": "show current time",
    "date": "show today's date",
    "calculate": "do basic math (example: calculate 12 + 8)",
    "quote": "get a random motivational quote",
    "joke": "tell a random joke",
    "fact": "share a random fact",
    "game": "play the number guessing game",
    "recommend": "activity suggestion by time (or test with: recommend 14)",
    "perceptron": "try the simple perceptron DL demo",
    "help": "show this help menu",
    "exit": "quit the assistant (exit / quit / bye)"
}


def print_help():
    lines = ["Here is what I can do:"]
    for cmd, desc in COMMANDS.items():
        lines.append(f"  - {cmd:<12} {desc}")
    return "\n".join(lines)
