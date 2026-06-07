def chatbot(user_input):
    user_input = user_input.lower()
    
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"
    elif "how are you" in user_input:
        return "I am doing great! Thank you!"
    elif "your name" in user_input:
        return "I am a simple AI Chatbot!"
    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"
    elif "help" in user_input:
        return "I can answer basic questions!"
    else:
        return "I don't understand. Please try again!"

print("Chatbot is running! Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    response = chatbot(user_input)
    print("Bot:", response)
    if "bye" in user_input.lower():
        break