def get_response(user_input):
    """
    Returns a response based on predefined rules.
    """
    lowered_input = user_input.lower()

    if "hello" in lowered_input or "hi" in lowered_input:
        return "Hello there!"
    elif "how are you" in lowered_input:
        return "I'm just a bot, but I'm doing great! How about you?"
    elif "your name" in lowered_input:
        return "I am a simple Python Chatbot."
    elif "bye" in lowered_input:
        return "Goodbye!"
    else:
        return "I don't understand that. Can you rephrase?"


def main():
    """
    Main function to run the chatbot.
    """
    print("Chatbot activated. Type 'bye' to exit.")

    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye! Have a great day.")
            break

        if user_input is None:
            print("Bot: Goodbye! Have a great day.")
            break

        if user_input.strip().lower() == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        response = get_response(user_input)
        print(f"Bot: {response}")


if __name__ == "__main__":
    main()