# Virtual AI Assistant (Mini Alexa)

A simple offline console-based Virtual AI Assistant built in Python 3 using only built-in modules (`datetime` and `random`).

## How to Run
1. Open terminal inside the `virtual-ai-assistant` folder.
2. Run:
   ```bash
   python main.py
   ```

## Commands
- `time` - shows the current system time
- `date` - shows today's date
- `calculate 12 + 8` - performs `+`, `-`, `*`, `/` safely (handles divide by zero and invalid input)
- `quote` - prints a random motivational quote
- `joke` - prints a random joke
- `fact` - prints a random fact
- `game` - starts a number guessing game (1 to 20, 5 tries)
- `recommend` - suggests an activity based on time of day (you can also test with `recommend 14`)
- `perceptron` - runs a simple perceptron calculation (inputs, weights, bias, step activation)
- `help` - lists all commands
- `exit` / `quit` / `bye` - closes the program

## Folder Structure
```text
virtual-ai-assistant/
|-- main.py
|-- greetings.py
|-- datetime_utils.py
|-- calculator.py
|-- content.py
|-- game.py
|-- ai_concepts.py
|-- help_menu.py
|-- README.md
```

## AI / ML / DL Concepts Used
- **Rule-Based System & Keyword Detection:** `if` rules and `has_keyword()` in `main.py`
- **Pattern Matching:** `.split()` expression check in `calculator.py`
- **Classification / Decision Tree Analogy:** `recommend_activity()` in `ai_concepts.py`
- **Session Memory Analogy:** storing and reusing `user_name` across replies
- **Perceptron & Forward Propagation:** `perceptron_demo()` and `step_activation()` in `ai_concepts.py`
