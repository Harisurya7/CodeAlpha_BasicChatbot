
# CodeAlpha Python Internship
# Basic Chatbot - Extended Version

import datetime

def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    if user_input in ["hi", "hello", "hey"]:
        return "Hello! Welcome to Python Chatbot."

    elif "how are you" in user_input:
        return "I am fine! Thanks for asking."

    elif "your name" in user_input:
        return "My name is Python Chatbot."

    elif "who created you" in user_input:
        return "I was created using Python programming."

    elif "what can you do" in user_input:
        return "I can chat with you and answer simple questions."

    elif "good morning" in user_input:
        return "Good morning! Have a wonderful day."

    elif "good afternoon" in user_input:
        return "Good afternoon! How can I help you?"

    elif "good evening" in user_input:
        return "Good evening! Nice to meet you."

    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome!"

    elif "python" in user_input:
        return "Python is a popular and beginner-friendly programming language."

    elif "study" in user_input:
        return "Keep learning every day. Small steps lead to big success!"

    elif "motivate me" in user_input:
        return "Believe in yourself! Never stop learning and improving."

    elif "time" in user_input:
        current_time = datetime.datetime.now()
        return "Current time is " + current_time.strftime("%H:%M:%S")

    elif "date" in user_input:
        current_date = datetime.datetime.now()
        return "Today's date is " + current_date.strftime("%d-%m-%Y")

    elif "joke" in user_input:
        return "Why do programmers prefer dark mode? Because light attracts bugs!"

    elif "help" in user_input:
        return "Ask about my name, Python, time, date, or request a joke."

    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand. Try asking something else."


def start_chatbot():
    print("=" * 40)
    print("       WELCOME TO PYTHON CHATBOT")
    print("=" * 40)
    print("Type 'help' to see available topics.")
    print("Type 'bye' to exit the chatbot.")
    print("-" * 40)

    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)

        print("Bot:", response)

        if user_input.lower().strip() in ["bye", "goodbye"]:
            break

    print("Chat session ended. Thank you!")


start_chatbot()
