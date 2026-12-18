print("================================")
print("       MY FIRST CHATBOT")
print("================================")

print("Hello! I'm your chatbot.")
print("You can talk to me.")
print("Type 'bye' to stop chatting.")

while True:

    user = input("You: ")

    if user == "Hello":
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am doing great! what about you?")

    elif user == "what is your name?":
        print("Bot: My name is Pythonbot.")

    elif user == "What can you do?":
        print("Bot: I can answer basic questions.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")

    else:
        print("Bot: Sorry, I don't understand that.")

