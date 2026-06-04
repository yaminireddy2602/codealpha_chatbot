def chatbot():
    print("================================")
    print("      BASIC PYTHON CHATBOT")
    print("Type 'bye' to exit")
    print("================================")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("yamini: Hi! Nice to meet you.")

        elif user == "hi":
            print("yamini: Hello! How can I help you?")

        elif user == "how are you":
            print("yamini: I am fine. Thank you.")

        elif user == "what is your name":
            print("yamini: My name is Python ChatBot.")

        elif user == "who created you":
            print("Bot: I was created using Python programming.")

        elif user == "what is python":
            print("yamini: Python is a popular programming language.")

        elif user == "what is ai":
            print("yamini: AI stands for Artificial Intelligence.")

        elif user == "what is machine learning":
            print("yamini: Machine Learning helps computers learn from data.")

        elif user == "what is chatbot":
            print("Bot: A chatbot is a program that interacts with users.")

        elif user == "what is coding":
            print("yamini: Coding is writing instructions for computers.")

        elif user == "good morning":
            print("yamini: Good Morning!")

        elif user == "good afternoon":
            print("yamini: Good Afternoon!")

        elif user == "good evening":
            print("yamini: Good Evening!")

        elif user == "tell me a joke":
            print("yamini: Why do programmers prefer dark mode? Because light attracts bugs!")

        elif user == "thank you":
            print("yamini: You're welcome!")

        elif user == "help":
            print("yamini: You can ask me about Python, AI, coding, or general greetings.")

        elif user == "bye":
            print("yamini: Goodbye! Have a nice day.")
            break

        else:
            print("yamini: Sorry, I don't understand that question.")

chatbot()