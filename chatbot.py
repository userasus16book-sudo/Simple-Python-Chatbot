print("Welcome to AI Chatbot!")

name = input("Please enter your name: ").strip()

print("Hello", name)
print("How can I help you?")

while True:
    message = input("You: ")
    message = message.lower().strip()

    if message == "exit" or message == "bye" or message == "goodbye":
        print("Bot: Goodbye", name, "! Have a nice day.")
        break

    elif message == "":
        print("Bot: Please enter something.")

    elif message == "hi" or message == "hii" or message == "hello" or message == "hey":
        print("Bot: Hello! How are you?")

    elif message == "how are you":
        print("Bot: I am fine. Thank you!")
        
    elif message == "good morning":
        print("Bot: Good morning! Have a great day.")

    elif message == "good afternoon":
        print("Bot: Good afternoon! How is your day going?")

    elif message == "good night":
        print("Bot: Good night! Sweet dreams.")

    elif message == "what is your name":
        print("Bot: I am a Python AI Chatbot.")

    elif message == "thank you" or message == "thanks":
        print("Bot: You're welcome!")

    else:
        print("Bot: Sorry, I don't understand.")
