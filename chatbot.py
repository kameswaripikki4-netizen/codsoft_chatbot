import datetime

def chatbot():
    print("Chatbot: Hello! I'm a simple chatbot. Type 'bye' to exit.")
while True:
        user_input = input("You: ").lower()
        
        if 'hello' in user_input or 'hi' in user_input:
            print("Chatbot: Hello there! How can I help you?")
        
        elif 'how are you' in user_input:
            print("Chatbot: I'm just a program, but I'm functioning properly. Thanks for asking!")

        elif 'time' in user_input:
            current_time = datetime.datetime.now().strftime("%H:%M")
            print(f"Chatbot: The current time is {current_time}.")

        elif 'date' in user_input:
            today = datetime.date.today().strftime("%B %d, %Y")
            print(f"Chatbot: Today's date is {today}.")

        elif 'your name' in user_input:
            print("Chatbot: I'm RuleBot, your simple rule-based assistant!")

        elif 'bye' in user_input:
            print("Chatbot: Goodbye! Have a great day!")
            break

        else:
            print("Chatbot: I'm not sure how to respond to that. Try asking something else.")

# Run the chatbot
chatbot()
