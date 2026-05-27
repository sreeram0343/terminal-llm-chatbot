"""Entry point for the terminal LLM chatbot."""

from chatbot import LLMChatbot


def main():
    """Run the interactive chatbot."""
    print("=" * 50)
    print("Terminal LLM Chatbot")
    print("=" * 50)
    print("Type 'exit' or 'quit' to close the chatbot.\n")

    chatbot = LLMChatbot()

    while True:
        try:
            user_input = input("You: ").strip()

            # Check for exit commands
            if user_input.lower() in ["exit", "quit", "q"]:
                print("Goodbye!")
                break

            # Skip empty inputs
            if not user_input:
                continue

            # Get response from chatbot
            print("\nChatbot: ", end="", flush=True)
            response = chatbot.chat(user_input)
            print(response)
            print()

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}\n")


if __name__ == "__main__":
    main()
