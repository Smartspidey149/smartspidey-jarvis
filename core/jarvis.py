import os
import platform
import datetime

while True:

    command = input("JARVIS > ")

    if command == "help":

        print("\nAvailable Commands:")
        print("help")
        print("time")
        print("date")
        print("status")
        print("whoami")
        print("pwd")
        print("list")
        print("read <file>")
        print("note <text>")
        print("show notes")
        print("remember <text>")
        print("memories")
        print("calc <expression>")
        print("run <command>")
        print("exit")

    elif command == "time":

        print(datetime.datetime.now().strftime("%H:%M:%S"))

    elif command == "date":

        print(datetime.datetime.now().strftime("%Y-%m-%d"))

    elif command == "status":

        print("\n=== LAB STATUS ===")
        print("Hostname:", platform.node())
        print("System:", platform.system())
        print("Release:", platform.release())
        print("CPU Cores:", os.cpu_count())

    elif command == "whoami":

        print("Current User:", os.getlogin())

    elif command == "pwd":

        print(os.getcwd())

    elif command == "list":

        print("\n=== FILES ===")
        for item in os.listdir():
            print(item)

    elif command.startswith("read "):

        filename = command[5:]

        try:
            with open(filename, "r") as file:
                print(file.read())

        except Exception as e:
            print("Error:", e)

    elif command.startswith("note "):

        note = command[5:]

        with open("notes.txt", "a") as file:
            file.write(note + "\n")

        print("Note saved.")

    elif command == "show notes":

        try:

            with open("notes.txt", "r") as file:

                print("\n--- NOTES ---\n")
                print(file.read())

        except:

            print("No notes found.")

    elif command.startswith("remember "):

        memory = command[9:]

        with open("memory.txt", "a") as file:
            file.write(memory + "\n")

        print("Memory saved.")

    elif command == "memories":

        try:

            with open("memory.txt", "r") as file:

                print("\n=== MEMORIES ===\n")
                print(file.read())

        except:

            print("No memories found.")

    elif command.startswith("calc "):

        expression = command[5:]

        try:
            result = eval(expression)
            print("Result:", result)

        except:
            print("Invalid expression.")

    elif command.startswith("run "):

        os.system(command[4:])

    elif command == "exit":

        print("Goodbye SmartSpidey.")
        break

    else:

        print("Unknown command.")
