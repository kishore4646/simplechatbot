# 🤖 Rule-Based AI Chatbot

> A beginner-friendly, fully functional AI Chatbot built in **pure Python 3** — no external libraries required.
> Developed as a **B.Tech Artificial Intelligence Internship Project**.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [Supported Commands](#-supported-commands)
- [Sample Interaction](#-sample-interaction)
- [How It Works](#-how-it-works)
- [Code Structure](#-code-structure)
- [Advantages & Limitations](#-advantages--limitations)
- [Future Enhancements](#-future-enhancements)
- [Project Report](#-project-report)
- [License](#-license)

---

## 🧠 Overview

This project implements a **Rule-Based AI Chatbot** using Python's built-in `if-elif-else` decision-making construct. The chatbot runs in a continuous loop in the terminal, accepts natural language input, and returns appropriate responses based on a predefined rule set.

It demonstrates fundamental Artificial Intelligence concepts — **knowledge representation**, **pattern matching**, and **natural language interaction** — in a clean, well-commented, beginner-friendly codebase.

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 Greetings | Responds to hi, hello, hey, howdy, and more |
| ❓ Q&A | Answers common questions about itself |
| 📅 Date & Time | Fetches and displays the real current date and time |
| ➗ Math Engine | Evaluates arithmetic expressions: `+` `-` `*` `/` |
| 🎭 Personality | Tells jokes, explains AI, greets by time of day |
| 🛡️ Error Handling | Handles empty input, division by zero, and Ctrl+C |
| 🎨 Welcome Banner | Attractive ASCII art banner on startup |
| 📖 Help Menu | Built-in `help` command lists all capabilities |
| 🔁 Continuous Loop | Keeps the session alive until an exit command |
| 🔒 No Dependencies | Uses only Python standard library (`datetime`, `re`) |

---

## 📁 Project Structure

```
rule-based-chatbot/
│
├── chatbot.py                   # Main Python source code
├── README.md                    # Project documentation (this file)
└── AI_Chatbot_Project_Report.docx  # Full internship project report
```

---

## ⚙️ Requirements

- **Python 3.6 or higher**
- No external packages — uses only the Python standard library

To check your Python version:

```bash
python3 --version
```

---

## 🚀 Getting Started

### 1. Clone or Download the Repository

```bash
git clone https://github.com/your-username/rule-based-chatbot.git
cd rule-based-chatbot
```

Or simply download `chatbot.py` directly.

### 2. Run the Chatbot

```bash
python3 chatbot.py
```

On Windows:

```bash
python chatbot.py
```

That's it — no `pip install` needed! 🎉

---

## 💻 Usage

Once started, you will see the welcome banner:

```
============================================================
   ██████╗██╗  ██╗ █████╗ ████████╗██████╗  ██████╗ ████████╗
  ...
         🤖  Rule-Based AI Chatbot  🤖
============================================================
  Welcome! I am ChatBot, your intelligent assistant.
  Type  'help'  to see what I can do.
  Type  'bye'   to exit the conversation.
============================================================

  You: _
```

Type any message and press **Enter**. Type `bye` (or `exit` / `quit`) to end the session.

---

## 📖 Supported Commands

### Greetings
| Input | Response |
|---|---|
| `hi` / `hello` / `hey` / `howdy` | Friendly greeting |
| `good morning` | Morning greeting ☀️ |
| `good night` | Night farewell 🌙 |

### Questions
| Input | Response |
|---|---|
| `how are you` | Status response |
| `what is your name` | Chatbot introduces itself |
| `what can you do` | Shows the help menu |
| `who created you` | Credits the developer |

### Date & Time
| Input | Response |
|---|---|
| `what is the date` / `today's date` | Current date (e.g., Saturday, 30 May 2026) |
| `what time is it` / `current time` | Current time (e.g., 10:35 AM) |

### Math Operations
Type any arithmetic expression in the format `number operator number`:

```
  You: 5 + 3
  🤖 The answer is: 8

  You: 10 / 4
  🤖 The answer is: 2.50

  You: 7 * 8
  🤖 The answer is: 56
```

Supports: `+` (add), `-` (subtract), `*` (multiply), `/` (divide)

### Personality & Fun
| Input | Response |
|---|---|
| `tell me a joke` | Programmer joke 😄 |
| `what is ai` | Brief explanation of AI |
| `what is python` | Brief explanation of Python |
| `thank you` / `thanks` | Polite acknowledgement |

### System
| Input | Action |
|---|---|
| `help` | Displays available commands |
| `bye` / `exit` / `quit` / `goodbye` | Ends the session gracefully |

---

## 🗣️ Sample Interaction

```
  You: hello
  🤖 Hello there! 😊 Great to see you! How can I help you today?

  You: what is your name
  🤖 My name is ChatBot 🤖
     I'm a rule-based AI assistant built in Python!

  You: who created you
  🤖 I was created by a passionate B.Tech student
     as part of an Artificial Intelligence internship project.
     Built entirely in Python 3 using rule-based logic! 🐍

  You: what is the date
  🤖 Today's date is: 📅 Thursday, 12 June 2026

  You: 25 * 4
  🤖 The answer is: 100

  You: tell me a joke
  🤖 Why do programmers prefer dark mode?
     Because light attracts bugs! 🐛😄

  You: random gibberish
  🤖 Hmm, I didn't quite understand that. 🤔
     Type 'help' to see what I can do for you!

  You: bye
  🤖 Goodbye! 👋 It was great chatting with you.
     Have a wonderful day! 😊
```

---

## ⚙️ How It Works

The chatbot follows a straightforward pipeline for every message:

```
User types message
       │
       ▼
Strip whitespace  →  Convert to lowercase
       │
       ▼
get_response(input)
       │
  ┌────┴─────────────────────────────────┐
  │  if-elif-else rule matching chain    │
  │                                      │
  │  1. Exit keywords?  → return EXIT    │
  │  2. Greetings?      → greeting msg   │
  │  3. Questions?      → answer msg     │
  │  4. Date/Time?      → datetime API   │
  │  5. Fun inputs?     → personality    │
  │  6. Math pattern?   → calculate      │
  │  7. No match        → default msg    │
  └──────────────────────────────────────┘
       │
       ▼
  Print response  →  Loop back
```

**Key design decisions:**

- **Input normalisation** (`lower()` + `strip()`) makes all matching case-insensitive with zero extra rules.
- **Regex math detection** (`re.search`) identifies arithmetic expressions embedded anywhere in the input.
- **EXIT sentinel** pattern keeps `get_response()` pure (no `sys.exit()` inside a helper function).
- **`if __name__ == "__main__"`** guard allows `chatbot.py` to be safely imported as a module.

---

## 🗂️ Code Structure

```
chatbot.py
│
├── print_banner()      # Section 1 — Displays the ASCII welcome banner
├── show_help()         # Section 2 — Prints the available commands menu
├── handle_math()       # Section 3 — Detects & evaluates arithmetic expressions
├── get_response()      # Section 4 — Core rule-based decision engine (if-elif-else)
├── main()              # Section 5 — Continuous conversation loop
└── __main__ guard      # Section 6 — Entry point protection
```

---

## ⚖️ Advantages & Limitations

### ✅ Advantages
- **Zero dependencies** — runs anywhere Python 3 is installed
- **Fully transparent** — every decision path is readable in the code
- **Instant responses** — no model loading or inference delay
- **Predictable** — same input always produces the same output
- **Easy to extend** — adding a new rule takes one `elif` block

### ❌ Limitations
- Cannot handle typos or rephrasing (e.g., `helo` won't match `hello`)
- No memory between turns — each message is processed independently
- Breaks down outside its predefined rule set
- Requires manual updates to improve or expand capabilities
- English only

---

## 🔮 Future Enhancements

- [ ] **Fuzzy matching** with `rapidfuzz` to tolerate typos
- [ ] **Conversation history** — remember previous turns in the session
- [ ] **JSON rule file** — load/edit rules without touching the Python code
- [ ] **GUI** using Tkinter or PyQt
- [ ] **Web interface** with Flask or FastAPI
- [ ] **Voice I/O** using `SpeechRecognition` + `pyttsx3`
- [ ] **NLP upgrade** — replace rule engine with spaCy intent classification
- [ ] **Multi-language** support

---

## 📄 Project Report

A complete **professional internship project report** (`AI_Chatbot_Project_Report.docx`) is included in this repository, covering:

- Abstract
- Algorithm (14-step)
- Flowchart
- How it works
- Annotated source code
- Sample I/O table
- Advantages & limitations
- Conclusion
- **12 Viva Voce Q&A pairs**
- Future enhancements

---

## 🎓 About

This project was developed as part of a **B.Tech Artificial Intelligence Internship**.

- **Domain:** Artificial Intelligence
- **Language:** Python 3
- **Concepts:** Rule-Based Systems, Pattern Matching, NLP basics
- **Standard Libraries Used:** `datetime`, `re`

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

```
MIT License — free to use, modify, and distribute with attribution.
```

---

<div align="center">

Made with ❤️ and Python 🐍 | B.Tech AI Internship Project

⭐ If this project helped you, consider giving it a star!

</div>
