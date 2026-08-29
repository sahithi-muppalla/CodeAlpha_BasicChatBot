def chatbot_responce(user_input):
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can i assist today?"
    elif "how are you" in user_input:
        return "I am functioning well, Thank you for asking"
    elif "your name" in user_input:
        return "I am your virtual assitant.You can call me Buddy"
    elif "thank you" in user_input:
        return "You're weclome!"
    elif "what can you do" in user_input:
        return "I can chat,answer simple questions and can give tou company"
    elif "bye" in user_input or "exit" in user_input or "quit" in user_input:
        return "Goodbye! Have a great day"
    else:
        return "I am sorry, I didn't understood it"
print("Hi! I am your virtual assistant. Type 'Bye' to exit")
print("_"*50)
while True:
    user_input=input()
    user_input=user_input.lower()
    responce=chatbot_responce(user_input)
    print(responce)
    if "bye" in user_input or "exit" in user_input or "quit" in user_input:
        break