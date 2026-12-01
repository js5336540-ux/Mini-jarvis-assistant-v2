import webbrowser
from datetime import datetime
import urllib.parse
import os

print("Mini Jarvis Version 5 Started!")

while True:

    command = input("You: ").lower()

    if command == "hello":
        print("Jarvis: Hello!")

    elif command == "time":
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Jarvis:", current_time)

    elif command == "date":
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("Jarvis:", current_date)

    elif command == "name":
        print("Jarvis: I am Mini Jarvis")

    elif command == "goal":
        print("Jarvis: Your goal is MCA")

    elif command == "google":
        print("Jarvis: Opening Google...")
        webbrowser.open("https://www.google.com")

    elif command == "youtube":
        print("Jarvis: Opening YouTube...")
        webbrowser.open("https://www.youtube.com")

    elif command == "calculator":

        num1 = int(input("First Number: "))
        num2 = int(input("Second Number: "))

        print("Addition =", num1 + num2)
        print("Subtraction =", num1 - num2)
        print("Multiplication =", num1 * num2)
        print("Division =", num1 / num2)
    elif command == "notepad":
        print("Jarvis: Opening notepad...")
        os.system("notepad")
    elif command == "calc":
        print("Jarvis: Opening Calculator...")
        os.system("calc")
    elif command == "help":
     print("""
Commands:
hello
time
date
name
goal
google
youtube
calculator
search <topic>
notepad
calc
exit
""")


    elif command.startswith("search"):

        query = command.replace("search ", "")

        print("Jarvis: Searching for", query)

        url = "https://www.google.com/search?q=" + urllib.parse.quote(query)

        webbrowser.open(url)

    elif command == "exit":
        print("Jarvis: Goodbye!")
        break

    else:
        print("Jarvis: I don't understand.")