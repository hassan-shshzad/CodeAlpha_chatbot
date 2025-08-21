# Simple Rule-Based Chatbot

def chatbot():
    print("🤖 Chatbot: Hello! I'm your friendly chatbot. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()  # take input and convert to lowercase

        if user_input in ["hello", "hi", "hey"]:
            print("🤖 Chatbot: Hi there! 👋")
        
        elif user_input in ["how are you", "how are you doing"]:
            print("🤖 Chatbot: I'm fine, thanks for asking! 😊")
        
        elif user_input in ["bye", "goodbye", "exit"]:
            print("🤖 Chatbot: Goodbye! Have a great day! 👋")
            break
        
        else:
            print("🤖 Chatbot: Sorry, I don't understand that. 😅")

# Run the chatbot
chatbot()
