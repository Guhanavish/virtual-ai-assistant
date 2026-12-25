# main.py
# Main loop for Mini Alexa Virtual AI Assistant
# AI concepts: Human-Computer Interaction loop, Keyword Detection, Intent Recognition, Rule-Based System

from greetings import print_banner, get_user_name, build_greeting, say_hello
from datetime_utils import get_current_date, get_current_time
from calculator import calculate, parse_expression
from content import get_random_quote, get_random_joke, get_random_fact
from game import play_guessing_game
from ai_concepts import recommend_activity, perceptron_demo
from help_menu import print_help


def clean_words(text):
    # Split input into words and remove common punctuation
    raw_words = text.split()
    cleaned = []
    for w in raw_words:
        cleaned.append(w.strip("?!.,"))
    return cleaned


def has_keyword(words, keywords):
    # ML analogy: simple similarity/keyword matching
    for w in words:
        if w in keywords:
            return True
    return False


def handle_command(user_input, user_name):
    text = user_input.strip().lower()

    if text == "":
        return "Please type something, or type 'help' to see commands.", False

    words = clean_words(text)

    # FR-11: Exit command
    if has_keyword(words, ["exit", "quit", "bye", "goodbye"]):
        return f"Goodbye, {user_name}! Have a great day.", True

    # FR-10: Help menu
    if has_keyword(words, ["help", "commands", "menu"]):
        return print_help(), False

    # FR-05: Calculator (works with 'calculate 12 + 8' or just '12 + 8')
    if has_keyword(words, ["calculate", "calc", "math"]):
        parts = text.split(maxsplit=1)
        if len(parts) == 2:
            expr = parts[1]
        else:
            expr = input("Enter calculation (like 12 + 8): ").strip()
        return calculate(expr), False

    if parse_expression(text) is not None:
        return calculate(text), False

    # FR-04: Time
    if has_keyword(words, ["time", "clock"]):
        return get_current_time(), False

    # FR-03: Date
    if has_keyword(words, ["date", "today"]):
        return get_current_date(), False

    # FR-06: Quote
    if has_keyword(words, ["quote", "quotes", "motivate", "motivation"]):
        return get_random_quote(), False

    # FR-07: Joke
    if has_keyword(words, ["joke", "jokes", "funny"]):
        return get_random_joke(), False

    # FR-08: Fact
    if has_keyword(words, ["fact", "facts", "trivia"]):
        return get_random_fact(), False

    # FR-09: Guessing game
    if has_keyword(words, ["game", "play", "guess"]):
        return play_guessing_game(user_name), False

    # FR-13: Rule-based recommendation (also accepts optional hour like 'recommend 14')
    if has_keyword(words, ["recommend", "activity", "suggest"]):
        parts = text.split()
        if len(parts) == 2:
            try:
                test_hour = int(parts[1])
                if 0 <= test_hour <= 23:
                    return recommend_activity(user_name, hour=test_hour), False
                else:
                    return "Please enter an hour between 0 and 23 (like: recommend 14).", False
            except ValueError:
                pass
        return recommend_activity(user_name), False

    # FR-14: Perceptron demo
    if has_keyword(words, ["perceptron", "neuron", "neural"]):
        return perceptron_demo(user_name), False

    # Mid-session greeting
    if has_keyword(words, ["hi", "hello", "hey"]):
        return say_hello(user_name), False

    # FR-12: Fallback response if nothing matches
    return "I'm not sure I understood that - type 'help' to see what I can do.", False


def main():
    print_banner()

    try:
        user_name = get_user_name()
        print("Assistant:", build_greeting(user_name))

        while True:
            user_input = input("\nYou: ")
            reply, should_exit = handle_command(user_input, user_name)
            print("Assistant:", reply)

            if should_exit:
                print("===========================================")
                break

    except (KeyboardInterrupt, EOFError):
        print("\nAssistant: Closing session. Goodbye!")
        print("===========================================")


if __name__ == "__main__":
    main()
