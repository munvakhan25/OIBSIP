import datetime
import webbrowser
def greet():
    print("Hello! I am your Virtual Assistant.")
    print("Type a command to continue.")
    print("Available commands: time, date, search, help, exit")
def show_time():
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print("Current Time:", current_time)
def show_date():
    current_date = datetime.datetime.now().strftime("%d %B %Y")
    print("Today's Date:", current_date)
def search_web():
    query = input("Enter what you want to search: ")
    if query.strip() == "":
        print("Search query cannot be empty.")
    else:
        webbrowser.open("https://www.google.com/search?q=" + query)
        print("Searching for:", query)
def help_menu():
    print("\n--- Help Menu ---")
    print("time   -> Show current time")
    print("date   -> Show today's date")
    print("search -> Search something on the web")
    print("exit   -> Exit the assistant\n")
greet()
while True:
    command = input("Command: ").lower()
    if command == "time":
        show_time()
    elif command == "date":
        show_date()
    elif command == "search":
        search_web()
    elif command == "help":
        help_menu()
    elif command == "exit":
        print("Goodbye! Have a nice day.")
        break
    else:
        print("Invalid command. Type 'help' to see available commands.")
