# Rule-Based AI Chatbot

print("🤖 ChatBot Started!")
print("Type 'bye', 'exit', or 'quit' to end the chat.\n")

while True:
    user_input = input("You: ").strip().lower()

    # Exit commands
    if user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a nice day. 👋")
        break

    # Greetings
    elif user_input in ["hello", "hi", "hey"]:
        print("Bot: Hello! How can I help you?")

    # Asking name
    elif "your name" in user_input:
        print("Bot: I am a Rule-Based AI Chatbot.")

    # Asking about chatbot
    elif "how are you" in user_input:
        print("Bot: I am fine. Thanks for asking!")

    # Help command
    elif "help" in user_input:
        print("Bot: You can greet me, ask my name, or say bye to exit.")

    # Time command
    elif "time" in user_input:
        print("Bot: Sorry, I cannot tell the current time yet.")

    # Fallback response
    else:
        print("Bot: I do not understand that.")