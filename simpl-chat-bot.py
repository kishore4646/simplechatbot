# ============================================================
# PROJECT  : Rule-Based AI Chatbot
# AUTHOR   : KISHORE B S
# LANGUAGE : Python 3
# ============================================================

# Import required standard libraries
import datetime   # For date and time responses
import re         # For parsing math expressions

# ─────────────────────────────────────────────
# SECTION 1 : Welcome Banner
# Displayed once when the program starts
# ─────────────────────────────────────────────
def print_banner():
    """Print an attractive welcome banner."""
    print("=" * 60)
    print("           Rule-Based AI Chatbot  ")
    print("=" * 60)
    print("  Welcome! I am ChatBot, your intelligent assistant.")
    print("  Type  'help'  to see what I can do.")
    print("  Type  'bye'   to exit the conversation.")
    print("=" * 60)
    print()


# ─────────────────────────────────────────────
# SECTION 2 : Help Menu
# Shows available commands to the user
# ─────────────────────────────────────────────
def show_help():
    """Display a list of supported commands."""
    print("\n  ── Available Commands ──────────────────────────")
    print("  Greetings   : hi, hello, hey")
    print("  Questions   : how are you, what is your name,")
    print("                what can you do, who created you")
    print("  Date & Time : what is the date, what time is it")
    print("  Math        : e.g.  5 + 3   12 / 4   7 * 8")
    print("  Exit        : bye, exit, quit")
    print("  ────────────────────────────────────────────────\n")


# ─────────────────────────────────────────────
# SECTION 3 : Math Handler
# Evaluates simple arithmetic from user input
# Supports: +  -  *  /
# ─────────────────────────────────────────────
def handle_math(user_input):
    """
    Detect and evaluate a basic math expression.
    Returns a response string, or None if no math found.
    """
    # Regex pattern matches:  <number> <operator> <number>
    # Allows optional spaces and decimal numbers
    pattern = r"(-?\d+\.?\d*)\s*([+\-*/])\s*(-?\d+\.?\d*)"
    match = re.search(pattern, user_input)

    if match:
        num1     = float(match.group(1))   # First operand
        operator = match.group(2)          # Operator (+, -, *, /)
        num2     = float(match.group(3))   # Second operand

        # Perform the appropriate arithmetic operation
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            # Guard against division by zero
            if num2 == 0:
                return "Oops! Division by zero is undefined in mathematics."
            result = num1 / num2

        # Format: show integer if result is whole, else 2 decimal places
        if result == int(result):
            return f"   The answer is: {int(result)}"
        else:
            return f"   The answer is: {result:.2f}"

    # Return None when no math expression is detected
    return None


# ─────────────────────────────────────────────
# SECTION 4 : Core Response Engine
# Maps user input to chatbot responses using
# if-elif-else decision making (Rule-Based AI)
# ─────────────────────────────────────────────
def get_response(user_input):
    """
    Analyse the user's input and return the appropriate response.
    All matching is case-insensitive (input is lowercased before calling).
    """

    # ── 4.1  Exit Commands ──────────────────────────────────
    if user_input in ("bye", "exit", "quit", "goodbye", "see you"):
        return "EXIT"   # Special sentinel; main loop will handle shutdown

    # ── 4.2  Help Command ───────────────────────────────────
    elif user_input == "help":
        show_help()
        return None    # show_help() already printed output

    # ── 4.3  Greetings ──────────────────────────────────────
    elif user_input in ("hi", "hello", "hey", "hiya", "howdy", "greetings"):
        return "   Hello there! 😊 Great to see you! How can I help you today?"

    # ── 4.4  How Are You ────────────────────────────────────
    elif user_input in ("how are you", "how are you?",
                        "how do you do", "are you okay",
                        "how's it going", "whats up", "what's up"):
        return ("   I'm doing fantastic, thank you for asking! 😄\n"
                "     As a chatbot I never have a bad day. How about you?")

    # ── 4.5  Chatbot Name ────────────────────────────────────
    elif user_input in ("what is your name", "what is your name?",
                        "what's your name", "who are you",
                        "tell me your name", "your name"):
        return ("   My name is ChatBot \n"
                "     I'm a rule-based AI assistant built in Python!")

    # ── 4.6  Capabilities ────────────────────────────────────
    elif user_input in ("what can you do", "what can you do?",
                        "what are your features", "your features",
                        "capabilities", "help me"):
        show_help()
        return None

    # ── 4.7  Creator / Author ────────────────────────────────
    elif user_input in ("who created you", "who created you?",
                        "who made you", "who built you",
                        "who is your creator", "who developed you"):
        return ("   I was created by a passionate B.Tech student\n"
                "     as part of an Artificial Intelligence internship project.\n"
                "     Built entirely in Python 3 using rule-based logic! 🐍")

    # ── 4.8  Current Date ────────────────────────────────────
    elif user_input in ("what is the date", "what is today's date",
                        "today's date", "current date", "date today",
                        "what date is it", "tell me the date"):
        today = datetime.date.today().strftime("%A, %d %B %Y")
        return f"   Today's date is: 📅 {today}"

    # ── 4.9  Current Time ────────────────────────────────────
    elif user_input in ("what time is it", "current time",
                        "what is the time", "tell me the time",
                        "time now", "time please"):
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"   The current time is: 🕐 {now}"

    # ── 4.10  Fun / Personality ──────────────────────────────
    elif user_input in ("tell me a joke", "joke", "say something funny"):
        return ("   Why do programmers prefer dark mode?\n"
                "     Because light attracts bugs! 🐛😄")

    elif user_input in ("what is ai", "what is artificial intelligence",
                        "define ai", "explain ai"):
        return ("   Artificial Intelligence (AI) is the simulation of\n"
                "     human intelligence processes by machines, especially\n"
                "     computer systems. It includes learning, reasoning,\n"
                "     and self-correction. 🧠")

    elif user_input in ("what is python", "what is python?",
                        "tell me about python", "about python"):
        return ("   Python is a high-level, interpreted programming language\n"
                "     known for its simplicity and readability.\n"
                "     It's widely used in AI, Data Science, Web Dev, and more! 🐍")

    elif user_input in ("thank you", "thanks", "thank you so much",
                        "thanks a lot", "thx", "ty"):
        return "   You're welcome! 😊 Happy to help anytime."

    elif user_input in ("good morning", "morning"):
        return "   Good morning! ☀️ Hope you have a wonderful day ahead!"

    elif user_input in ("good night", "goodnight", "night"):
        return "   Good night! 🌙 Sweet dreams. Take care!"

    # ── 4.11  Math Detection ─────────────────────────────────
    # Check for arithmetic expressions (e.g., 5 + 3, 10 / 2)
    else:
        math_response = handle_math(user_input)
        if math_response:
            return math_response

        # ── 4.12  Unknown Input (Default) ────────────────────
        return ("   Hmm, I didn't quite understand that. 🤔\n"
                "     Type 'help' to see what I can do for you!")


# ─────────────────────────────────────────────
# SECTION 5 : Main Conversation Loop
# Keeps the chatbot running until the user
# types an exit command
# ─────────────────────────────────────────────
def main():
    """Entry point — starts the chatbot session."""

    # Display the welcome banner
    print_banner()

    # ── Continuous conversation loop ─────────────────────────
    while True:
        try:
            # Prompt user for input and strip extra whitespace
            raw_input  = input("  You: ").strip()

            # Ignore empty input (user just pressed Enter)
            if not raw_input:
                print("   Please type something! Try 'help' for options.\n")
                continue

            # Normalise input to lowercase for case-insensitive matching
            user_input = raw_input.lower()

            # Get the chatbot's response
            response = get_response(user_input)

            # Handle exit sentinel
            if response == "EXIT":
                print()
                print("   Goodbye! 👋 It was great chatting with you.")
                print("     Have a wonderful day! 😊")
                print("=" * 60)
                break

            # Print response if available (None means already printed)
            if response:
                print(response)
                print()   # Blank line for readability

        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\n   Session interrupted. Goodbye! 👋\n")
            break


# ─────────────────────────────────────────────
# SECTION 6 : Program Entry Point
# Ensures main() runs only when executed
# directly (not when imported as a module)
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()