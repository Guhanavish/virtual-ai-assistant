# greetings.py
# Handles startup greeting and storing the user's name for the session (FR-01, FR-02)
# ML concept analogy: remembering user details during a session

def print_banner():
    print("===========================================")
    print("        MINI ALEXA - VIRTUAL ASSISTANT     ")
    print("===========================================")


def get_user_name():
    # Ask for user name on startup and make sure it's not blank
    print("Assistant: Hi! I'm Mini Alexa. What's your name?")
    while True:
        name = input("You: ").strip()
        if name != "":
            return name
        print("Assistant: Please enter your name first.")


def build_greeting(user_name):
    # Welcome message using the stored name
    return f"Nice to meet you, {user_name}! Type 'help' to see what I can do."


def say_hello(user_name):
    # Reply if user says hi/hello during the chat
    return f"Hey {user_name}! How can I help you?"
