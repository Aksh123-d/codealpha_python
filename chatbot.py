
def chatbot_response(message):

    message = message.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi! How are you?"

    elif message == "how are you":
        return "I am fine, thanks!"

    elif message == "what is your name":
        return "I am a Python chatbot!"

    elif message == "thank you":
        return "You're welcome!"

    elif message == "bye":
        return "Goodbye!"

    else:
        return "Sorry, I don't understand!"


print("Welcome to Python Chatbot!")
print("Type 'bye' to exit.")

while True:

    user = input("You: ")

    response = chatbot_response(user)

    print("Chatbot:", response)

    if user.lower().strip() == "bye":
        break
