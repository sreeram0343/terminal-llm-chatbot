"""Entry point for the terminal LLM chatbot."""

from chatbot import LLMChatbot
from utils import CommandHandler, format_response


def main():
    """Run the interactive chatbot."""
    print("\n" + "=" * 50)
    print("🤖 Terminal LLM Chatbot")
    print("=" * 50)
    print("Type '/help' for commands or start chatting!\n")

    chatbot = LLMChatbot()

    while True:
        try:
            user_input = input("You: ").strip()

            # Skip empty inputs
            if not user_input:
                continue

            # Handle commands
            if CommandHandler.is_command(user_input):
                command, args = CommandHandler.get_command(user_input)
                
                if command == "/exit" or command == "/quit":
                    print("\n👋 Goodbye!")
                    break
                
                elif command == "/help":
                    print(CommandHandler.show_help())
                
                elif command == "/clear":
                    chatbot.clear_history()
                    print("🗑️  Conversation history cleared!")
                
                elif command == "/new":
                    chatbot.clear_history()
                    print("📝 Started a new conversation!")
                
                elif command == "/status":
                    status = chatbot.get_history_summary()
                    print(f"\n📊 Conversation Status:")
                    print(f"  Messages exchanged: {status['message_count'] * 2}")
                    print(f"  Model: {status['model']}\n")
                
                elif command == "/save":
                    filepath = chatbot.save_conversation(args)
                    print(f"💾 Conversation saved to: {filepath}")
                
                elif command == "/load":
                    if not args:
                        print("❌ Usage: /load <filename>")
                        print(CommandHandler.list_conversations())
                    else:
                        if chatbot.load_conversation(args):
                            print(f"✅ Loaded conversation from: {args}")
                        else:
                            print(f"❌ File not found: {args}")
                
                elif command == "/list":
                    print(CommandHandler.list_conversations())
                
                else:
                    print(f"❌ Unknown command: {command}")
                    print("Type '/help' for available commands.")
                continue

            # Get response from chatbot
            print(f"\n🤖 Chatbot: ", end="", flush=True)
            response = chatbot.chat(user_input)
            print(response)
            print()

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ An error occurred: {e}\n")


if __name__ == "__main__":
    main()
