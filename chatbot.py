import re
import datetime
import random
def chatbot_response(user_input):
    user_input = user_input.lower()
    if re.search(r'\b(hi|hello|hey)\b', user_input):
        return "Hello! I am your AI assistant. How can I help you today?"
    elif "how are you" in user_input or "how's it going" in user_input:
        return "I'm doing great, thank you for asking! Optimizing my circuits. How about you?"
    elif "your name" in user_input or "who are you" in user_input:
        return "I am a simple rule-based chatbot created for my CODSOFT internship!"
    elif "codsoft" in user_input or "internship" in user_input:
        return "CODSOFT is an awesome platform for students to learn and grow through practical tasks!"
    elif "help" in user_input or "commands" in user_input:
        return (
            "Here are some things you can ask me:\n"
            "   Greetings -> 'Hi' or 'Hello'\n"
            "   About me -> 'Who are you?' or 'Your name?'\n"
            "   Time/Date -> 'What is the time?' or 'What is today's date?'\n"
            "   Math -> 'Calculate 10 and 20' (Just give two numbers)\n"
            "   Jokes -> 'Tell me a joke'\n"
            "   About internship -> 'Tell me about Codsoft'\n"
            "   Exit -> Type 'bye'"
        )
    elif "time" in user_input or "date" in user_input:
        now = datetime.datetime.now()
        current_time = now.strftime("%H:%M:%S")
        current_date = now.strftime("%Y-%m-%d")  
        return f"Today's date is {current_date} and the current time is {current_time}."
    elif "calculate" in user_input or "add" in user_input:
        numbers = [int(s) for s in user_input.split() if s.isdigit()]
        if len(numbers) >= 2:
            return f"The sum of those numbers is {sum(numbers)}!"
        else:
            return "I can help with basic addition! Just type 'calculate 5 and 10'."
    elif "joke" in user_input or "laugh" in user_input:
        jokes = [
            "Why do programmers wear glasses? Because they can't C#!",
            "Why did the computer go to the doctor? Because it had a virus!",
            "There are 10 types of people in the world: those who understand binary, and those who don't." 
        ]    
        return random.choice(jokes)
    elif re.search(r'\b(bye|goodbye|exit|see you)\b', user_input):
        return "Goodbye! Have a wonderful day ahead. Don't forget to code!"
    else:
        return "I am sorry, I didn't quite catch that. Type 'help' to see what I can do!"
print(" CODSOFT AI CHATBOT (Type 'bye' to exit the chat) ")
print("Chatbot: Hello! Type 'help' to see my features.\n")
while True:
    user_query = input("You: ")
    response = chatbot_response(user_query)
    print(f"Chatbot: {response}\n")
    if "goodbye" in response.lower() or "bye" in user_query.lower():
        break