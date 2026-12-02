import os
import sys
import json
import time
import random
import subprocess

APP_NAME = "PYTHONX"
VERSION = "1.0"

DATA_FILE = "progress.json"


# COLORS
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"


# DATABASE
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)

    return {
        "xp": 0,
        "completed": [],
        "level": 1
    }


data = load_data()


def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def clear():
    os.system("clear")


def banner():
    print(CYAN + BOLD)
    print("""
██████╗ ██╗   ██╗████████╗██╗  ██╗
██╔══██╗╚██╗ ██╔╝╚══██╔══╝██║  ██║
██████╔╝ ╚████╔╝    ██║   ███████║
██╔═══╝   ╚██╔╝     ██║   ██╔══██║
██║        ██║      ██║   ██║  ██║
╚═╝        ╚═╝      ╚═╝   ╚═╝  ╚═╝

       ULTIMATE PYTHON LEARNING
""")
    print(RESET)


# LESSON DATABASE
lessons = [
    {
        "title": "Python Introduction",
        "code": 'print("Hello World")',
        "description": "Print displays text on the screen."
    },
    {
        "title": "Variables",
        "code": 'name = "PythonX"\nage = 15\nprint(name)\nprint(age)',
        "description": "Variables store information."
    },
    {
        "title": "Numbers",
        "code": "a = 10\nb = 20\nprint(a + b)",
        "description": "Python supports mathematical operations."
    },
    {
        "title": "Strings",
        "code": 'text = "Learn Python"\nprint(text.upper())',
        "description": "Strings store text."
    },
    {
        "title": "If Else",
        "code": 'age = 18\n\nif age >= 18:\n    print("Adult")\nelse:\n    print("Young")',
        "description": "Conditions control program decisions."
    },
    {
        "title": "For Loop",
        "code": 'for i in range(1, 11):\n    print(i)',
        "description": "Loops repeat instructions."
    },
    {
        "title": "While Loop",
        "code": 'count = 1\nwhile count <= 5:\n    print(count)\n    count += 1',
        "description": "While loops repeat while a condition is true."
    },
    {
        "title": "Functions",
        "code": 'def hello():\n    print("Welcome to PythonX!")\n\nhello()',
        "description": "Functions organize reusable code."
    },
    {
        "title": "Lists",
        "code": 'fruits = ["Apple", "Mango", "Banana"]\nprint(fruits)',
        "description": "Lists store multiple values."
    },
    {
        "title": "Dictionaries",
        "code": 'student = {\n    "name": "Alex",\n    "age": 15\n}\nprint(student)',
        "description": "Dictionaries store key-value pairs."
    },
    {
        "title": "Classes",
        "code": 'class Student:\n    def __init__(self, name):\n        self.name = name\n\ns = Student("Alex")\nprint(s.name)',
        "description": "Classes help create objects."
    }
]


# HOME
def home():
    clear()
    banner()

    print(GREEN + "1. Python Lessons")
    print("2. Python Code Runner")
    print("3. Coding Challenges")
    print("4. Python Quiz")
    print("5. Python Projects")
    print("6. My Progress")
    print("7. About PythonX")
    print("8. Exit" + RESET)

    choice = input("\nSelect option: ")

    if choice == "1":
        lesson_menu()

    elif choice == "2":
        code_runner()

    elif choice == "3":
        challenges()

    elif choice == "4":
        quiz()

    elif choice == "5":
        projects()

    elif choice == "6":
        progress()

    elif choice == "7":
        about()

    elif choice == "8":
        save_data()
        print("Thanks for using PythonX!")
        sys.exit()

    else:
        input("Invalid option. Press Enter.")


# LESSONS
def lesson_menu():
    clear()
    banner()

    for i, lesson in enumerate(lessons, 1):
        print(f"{i}. {lesson['title']}")

    print("0. Back")

    choice = input("\nChoose lesson: ")

    if choice == "0":
        return

    try:
        index = int(choice) - 1
        lesson = lessons[index]

        clear()

        print(YELLOW + lesson["title"])
        print(RESET)

        print(lesson["description"])

        print("\nCODE:")
        print(CYAN + lesson["code"] + RESET)

        print("\n1. Run Code")
        print("2. Complete Lesson")
        print("3. Back")

        action = input("\nChoose: ")

        if action == "1":
            run_python(lesson["code"])

        elif action == "2":
            if lesson["title"] not in data["completed"]:
                data["completed"].append(lesson["title"])
                data["xp"] += 20
                update_level()
                save_data()

            print(GREEN + "Lesson completed! +20 XP")

        input("\nPress Enter...")

    except (ValueError, IndexError):
        input("Invalid lesson. Press Enter.")


# PYTHON RUNNER
def run_python(code):
    print("\nOUTPUT:\n")

    try:
        # Execute a temporary Python program.
        # This runner is intended for trusted learning examples.
        exec(code, {"__builtins__": __builtins__})

    except Exception as e:
        print(RED + "Error:", e + RESET)


def code_runner():
    clear()
    banner()

    print("PYTHON CODE EDITOR")
    print("Enter your Python code.")
    print("Type END on a separate line to finish.\n")

    lines = []

    while True:
        line = input(">>> ")

        if line == "END":
            break

        lines.append(line)

    code = "\n".join(lines)

    clear()

    print("YOUR OUTPUT:\n")

    run_python(code)

    input("\nPress Enter...")


# LEVEL SYSTEM
def update_level():
    data["level"] = (data["xp"] // 100) + 1


# CHALLENGES
challenge_list = [
    {
        "question": "Print Hello World",
        "answer": 'print("Hello World")'
    },
    {
        "question": "Create a variable named age with value 15",
        "answer": "age = 15"
    },
    {
        "question": "Print the sum of 10 and 20",
        "answer": "print(10 + 20)"
    }
]


def challenges():
    clear()
    banner()

    challenge = random.choice(challenge_list)

    print(YELLOW + "CODING CHALLENGE")
    print(RESET)

    print(challenge["question"])

    answer = input("\nYour answer: ")

    if answer.strip() == challenge["answer"]:
        print(GREEN + "Correct! +50 XP")
        data["xp"] += 50
        update_level()
        save_data()

    else:
        print(RED + "Not quite! Try again next time.")
        print("Expected example:", challenge["answer"])

    input("\nPress Enter...")


# QUIZ
questions = [
    ("Which function prints text?", ["print", "input", "run"], "1"),
    ("Which symbol starts a comment?", ["@", "#", "$"], "2"),
    ("Which type stores multiple values?", ["List", "Number", "Boolean"], "1"),
    ("Which keyword defines a function?", ["class", "def", "for"], "2"),
    ("Which loop repeats over a sequence?", ["if", "for", "else"], "2")
]


def quiz():
    clear()
    banner()

    score = 0

    random_questions = random.sample(
        questions,
        len(questions)
    )

    for question, options, correct in random_questions:

        print("\n" + question)

        for i, option in enumerate(options, 1):
            print(f"{i}. {option}")

        answer = input("Answer: ")

        if answer == correct:
            print(GREEN + "Correct!" + RESET)
            score += 1

        else:
            print(RED + "Incorrect!" + RESET)

    print("\nYOUR SCORE:", score, "/", len(questions))

    if score >= 3:
        data["xp"] += score * 10
        update_level()
        save_data()

        print(GREEN + "XP Earned!")

    input("\nPress Enter...")


# PROJECTS
project_list = [
    "Calculator",
    "Number Guessing Game",
    "Rock Paper Scissors",
    "Digital Clock",
    "Password Generator",
    "To-Do List",
    "Student Management System",
    "Library Management System",
    "Quiz Application",
    "Contact Book",
    "Expense Tracker",
    "Banking Simulator",
    "Tic Tac Toe",
    "Weather App Demo",
    "Text Adventure Game"
]


def projects():
    clear()
    banner()

    print("PYTHON PROJECT LIBRARY\n")

    for i, project in enumerate(project_list, 1):
        print(f"{i}. {project}")

    input("\nPress Enter to return...")


# PROGRESS
def progress():
    clear()
    banner()

    print(YELLOW + "YOUR LEARNING PROGRESS")
    print(RESET)

    print("XP:", data["xp"])
    print("LEVEL:", data["level"])

    print(
        "COMPLETED LESSONS:",
        len(data["completed"])
    )

    print("\nCompleted lessons:")

    for lesson in data["completed"]:
        print(GREEN + "- " + lesson + RESET)

    input("\nPress Enter...")


# ABOUT
def about():
    clear()
    banner()

    print("PythonX")
    print("Version:", VERSION)

    print("""
Learn Python from beginner to advanced.

Features:
- Python Lessons
- Coding Challenges
- Python Quiz
- Code Runner
- Project Library
- XP System
- Progress Tracking

Made for learning Python programming.
""")

    input("Press Enter...")


# MAIN APPLICATION
def main():
    while True:
        home()


if __name__ == "__main__":
    main()