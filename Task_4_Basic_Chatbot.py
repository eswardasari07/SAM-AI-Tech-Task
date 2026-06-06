# ================================================
#  TASK 4 - Basic Chatbot
#  SAM AI Technologies Internship
#  Concepts: if-elif, functions, loops, input/output
# ================================================

# -- Chatbot reply function --
def get_reply(user_input):
    # Convert to lowercase so "Hello" and "hello" both work
    msg = user_input.lower().strip()

    # -- Greetings --
    if msg == "hello" or msg == "hi" or msg == "hey":
        return "Hi there! How can I help you today?"

    elif msg == "good morning":
        return "Good morning! Hope you have a great day!"

    elif msg == "good night":
        return "Good night! Sleep well!"

    # -- How are you --
    elif msg == "how are you" or msg == "how are you?":
        return "I am fine, thank you! How about you?"

    elif msg == "i am fine" or msg == "i'm fine" or msg == "good":
        return "That's great to hear!"

    elif msg == "not good" or msg == "i am sad" or msg == "bad":
        return "I'm sorry to hear that. Hope things get better soon!"

    # -- About the bot --
    elif msg == "what is your name" or msg == "what's your name":
        return "I am Eswar Bot, your personal assistant!"

    elif msg == "who made you" or msg == "who created you":
        return "I was created as part of the SAM AI Technologies internship project."

    elif msg == "what can you do" or msg == "help":
        return ("I can chat with you and answer simple questions!\n"
                "Try one of these commands:\n"
                "  hello, hi, hey\n"
                "  good morning, good night\n"
                "  how are you\n"
                "  i am fine, i'm fine, good\n"
                "  not good, i am sad, bad\n"
                "  what is your name, what's your name\n"
                "  who made you, who created you\n"
                "  tell me a joke, joke, another joke, one more joke\n"
                "  what is python\n"
                "  what is ai, what is artificial intelligence\n"
                "  what is your favourite language\n"
                "  what is the time, time\n"
                "  thank you, thanks\n"
                "  ok, okay, alright, yes, no\n"
                "  bye, goodbye, exit, quit")

    # -- Time --
    elif msg == "what is the time" or msg == "time" or msg == "tell me the time":
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        return "The current time is " + current_time + "."

    # -- Jokes --
    elif msg == "tell me a joke" or msg == "joke":
        return "Why do programmers prefer dark mode? Because light attracts bugs!"

    elif msg == "another joke" or msg == "one more joke":
        return "Why was the computer cold? Because it left its Windows open!"

    # -- Useful info --
    elif msg == "what is python":
        return "Python is a popular, easy-to-learn programming language used in AI, web, and data science."

    elif msg == "what is ai" or msg == "what is artificial intelligence":
        return "AI is the simulation of human intelligence by machines to perform tasks like learning and problem-solving."

    elif msg == "what is your favourite language":
        return "Python, of course! It's clean, simple, and powerful."

    # -- Small talk --
    elif msg == "thank you" or msg == "thanks":
        return "You're welcome! Always happy to help."

    elif msg == "ok" or msg == "okay" or msg == "alright":
        return "Great! Is there anything else I can help you with?"

    elif msg == "yes":
        return "Sure! Go ahead, I'm listening."

    elif msg == "no":
        return "Okay! Let me know if you need anything."

    # -- Farewell --
    elif msg == "bye" or msg == "goodbye" or msg == "exit" or msg == "quit":
        return "QUIT"

    # -- Unknown input --
    else:
        return "Hmm, I did not understand that. Type 'help' to see what I can do."


# -- Main Program --
def main():
    print("========================================")
    print("       WELCOME TO ESWAR'S CHATBOT")
    print("   Your Personal Python Assistant")
    print("========================================")
    print("  Type 'help' to see available commands.")
    print("  Type 'bye' to exit.")
    print("----------------------------------------")

    # Keep track of how many messages sent
    message_count = 0

    while True:
        user_input = input("\nYou: ")

        # Skip empty input
        if user_input.strip() == "":
            print("Eswar Bot: Please type something!")
            continue

        message_count = message_count + 1

        # Get reply from function
        reply = get_reply(user_input)

        # Check if user wants to quit
        if reply == "QUIT":
            print("Eswar Bot: Goodbye! It was nice chatting with you.")
            print("         Total messages exchanged: " + str(message_count))
            print("========================================")
            break

        print("Eswar Bot: " + reply)


# -- Run the chatbot --
main()