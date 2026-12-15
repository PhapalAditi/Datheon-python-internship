import datetime
import random

print("================================")
print("   WELCOME TO PYTHON CHATBOT")
print("================================")

name = input("Hello! What is your name? ")

print("Nice to meet you,", name)
print("I am Python Chatbot.")
print("You can ask me simple questions.")
print("Type 'bye' to exit.")

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? Because it left its Windows open!",
    "Why do Python programmers wear glasses? Because they cannot C!"
]

while True:

    user = input("\nYou: ").lower().strip()

    if "hello" in user or "hi" in user:
        print("Bot: Hello! How can I help you?")

    elif "good morning" in user:
        print("Bot: Good morning! Have a great day!")

    elif "how are you" in user:
        print("Bot: I am fine. Thank you!")

    elif "your name" in user:
        print("Bot: My name is Python Chatbot.")

    elif "who created you" in user:
        print("Bot: I was created by Aditi using Python.")

    elif "what can you do" in user:
        print("Bot: I can answer simple questions, tell jokes and help with study.")

    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("Bot: Current time is", current_time)

    elif "date" in user:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's date is", current_date)

    elif "what is python" in user:
        print("Bot: Python is a popular programming language.")

    elif "what is ai" in user:
        print("Bot: AI stands for Artificial Intelligence.")

    elif "what is dsa" in user:
        print("Bot: DSA stands for Data Structures and Algorithms.")

    elif "what is list" in user:
        print("Bot: A list is a collection of items in Python.")

    elif "what is tuple" in user:
        print("Bot: A tuple is an ordered and immutable collection.")

    elif "what is loop" in user:
        print("Bot: A loop is used to repeat a block of code.")

    elif "joke" in user:
        print("Bot:", random.choice(jokes))

    elif "thank you" in user:
        print("Bot: You're welcome!")

    elif "bye" in user:
        print("Bot: Goodbye", name, "! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")

print("\nChat ended. Thank you for chatting!")
